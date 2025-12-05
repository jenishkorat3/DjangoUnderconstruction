from django.shortcuts import render
from .models import UnderConstruction
from decouple import config


class UnderConstructionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_staff:
            return self.get_response(request)

        uc_key = config("MAINTENANCE_BYPASS_KEY")
        if 'u' in request.GET and request.GET['u'] == uc_key:
            request.session['bypass_maintenance'] = True
            request.session.set_expiry(0)  #at_browser_close

        if request.session.get('bypass_maintenance'):
            return self.get_response(request)

        try:
            uc = UnderConstruction.objects.first()
            if uc and uc.is_under_construction:
                context = {
                    'note': uc.note,
                    'duration': uc.duration,
                }
                return render(request, 'uc/uc.html', context)
        except:
            pass
        return self.get_response(request)
