from django.shortcuts import render


def test(request):
    return render(request, "test.html", {"device": request.device})


def test_filters(request):
    return render(request, "test_filters.html", {"request": request})
