from datetime import datetime, timezone
from functools import wraps

from bson import ObjectId
from bson.errors import InvalidId
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from pymongo.errors import PyMongoError

from .ai import add_ai, ai_enabled
from .analyzer import analyze
from .extractor import extract_text
from .forms import SignUpForm
from .mongo import contracts
from .rules import RULES


def mongo_guard(view):
    """Show a friendly page if MongoDB is not running."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        try:
            return view(request, *args, **kwargs)
        except PyMongoError:
            return render(request, "core/error.html", status=503)
    return wrapper


def _oid(doc_id):
    try:
        return ObjectId(doc_id)
    except InvalidId:
        raise Http404


def landing(request):
    return render(request, "core/landing.html", {"rules": RULES})


def signup(request):
    if request.user.is_authenticated:
        return redirect("upload")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("upload")
    return render(request, "core/signup.html", {"form": form})


@login_required
@mongo_guard
def upload(request):
    error = None
    if request.method == "POST":
        f = request.FILES.get("contract")
        pasted = request.POST.get("text", "").strip()
        text, name = "", ""
        try:
            if f:
                text, name = extract_text(f), f.name
            elif pasted:
                text, name = pasted, "Pasted text"
            else:
                error = "Choose a file or paste the contract text."
        except ValueError as e:
            error = str(e)
        except Exception:
            error = "Could not read this file. Try another one."
        if not error and not text.strip():
            error = "No text found. If it is a scanned PDF, use a text-based file."
        if not error:
            analysis = add_ai(analyze(text), text)   # rules first, then Gemini
            doc = {
                "user_id": request.user.id,
                "filename": name,
                "uploaded_at": datetime.now(timezone.utc),
                **analysis,
            }
            res = contracts.insert_one(doc)
            return redirect("result", doc_id=str(res.inserted_id))
    return render(request, "core/upload.html", {"error": error, "ai_on": ai_enabled()})


@login_required
@mongo_guard
def result(request, doc_id):
    doc = contracts.find_one({"_id": _oid(doc_id), "user_id": request.user.id})
    if not doc:
        raise Http404
    return render(request, "core/result.html", {"doc": doc})


@login_required
@mongo_guard
def dashboard(request):
    docs = []
    for d in contracts.find({"user_id": request.user.id}, {"findings": 0}).sort("uploaded_at", -1):
        d["id"] = str(d["_id"])   # templates cannot use _id
        docs.append(d)
    return render(request, "core/dashboard.html", {"docs": docs})


@login_required
@require_POST
@mongo_guard
def delete(request, doc_id):
    contracts.delete_one({"_id": _oid(doc_id), "user_id": request.user.id})
    return redirect("dashboard")
