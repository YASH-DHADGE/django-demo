import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Note

VALID_CATEGORIES = {choice[0] for choice in Note.CATEGORY_CHOICES}


def _parse_json_body(request):
    try:
        data = json.loads(request.body.decode("utf-8")) if request.body else {}
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, JsonResponse({"error": "Invalid JSON body"}, status=400)
    if not isinstance(data, dict):
        return None, JsonResponse({"error": "JSON body must be an object"}, status=400)
    return data, None


@csrf_exempt
@require_http_methods(["GET", "POST"])
def note_list_create(request):
    if request.method == "GET":
        qs = Note.objects.all()
        category = request.GET.get("category")
        if category:
            qs = qs.filter(category=category)
        pinned = request.GET.get("is_pinned")
        if pinned is not None:
            qs = qs.filter(is_pinned=pinned.lower() in {"true", "1", "yes"})
        search = request.GET.get("search")
        if search:
            qs = qs.filter(title__icontains=search) | qs.filter(content__icontains=search)
        return JsonResponse([note.to_dict() for note in qs], safe=False)

    data, err = _parse_json_body(request)
    if err:
        return err

    title = (data.get("title") or "").strip()
    if not title:
        return JsonResponse({"error": "title is required"}, status=400)

    category = data.get("category", "general")
    if category not in VALID_CATEGORIES:
        return JsonResponse(
            {"error": f"category must be one of {sorted(VALID_CATEGORIES)}"},
            status=400,
        )

    note = Note.objects.create(
        title=title,
        content=data.get("content", ""),
        category=category,
        is_pinned=bool(data.get("is_pinned", False)),
    )
    return JsonResponse(note.to_dict(), status=201)


@csrf_exempt
@require_http_methods(["GET", "PATCH", "PUT", "DELETE"])
def note_detail(request, note_id):
    try:
        note = Note.objects.get(pk=note_id)
    except Note.DoesNotExist:
        return JsonResponse({"error": f"Note {note_id} not found"}, status=404)

    if request.method == "GET":
        return JsonResponse(note.to_dict())

    if request.method == "DELETE":
        note.delete()
        return JsonResponse({"deleted": note_id}, status=200)

    data, err = _parse_json_body(request)
    if err:
        return err

    if "title" in data:
        title = (data.get("title") or "").strip()
        if not title:
            return JsonResponse({"error": "title cannot be empty"}, status=400)
        note.title = title

    if "content" in data:
        note.content = data["content"]

    if "category" in data:
        if data["category"] not in VALID_CATEGORIES:
            return JsonResponse(
                {"error": f"category must be one of {sorted(VALID_CATEGORIES)}"},
                status=400,
            )
        note.category = data["category"]

    if "is_pinned" in data:
        note.is_pinned = bool(data["is_pinned"])

    note.save()
    return JsonResponse(note.to_dict())
