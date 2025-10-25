from django.shortcuts import render

def whoamI(request):
    context = {
        'school': '台北商業大學',
        'department': '五專資管科',
        'student_id': '11256041',
        'name': '林芯妤',
    }
    return render(request, 'who/whoamI.html', context)

