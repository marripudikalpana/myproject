from django.core.exceptions import ValidationError
class CustomeMiddleWare:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if request.method=='POST' and \
           'db/insert' in request.path_info:
            if int(request.POST['esal'])<0:
                raise ValidationError('Negative salaries are not allowed')
        resp=self.get_response(request)
        return resp