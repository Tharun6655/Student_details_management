from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect 
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'school_app/student_list.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'school_app/student_detail.html', {'student': student})



def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect('student_list')
    return render(request, 'school_app/student_confirm_delete.html', {'student': student})