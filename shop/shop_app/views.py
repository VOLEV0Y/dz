from django.shortcuts import render

def calculator_view(request):
    result = None
    a_value = ""
    b_value = ""
    
    if request.method == 'POST':
        a_str = request.POST.get('a', '')
        b_str = request.POST.get('b', '')
        operation = request.POST.get('operation', '')
        
        a = float(a_str)
        b = float(b_str)
        
        if operation == '+':
            result = a + b
        elif operation == '-':
            result = a - b
        elif operation == '*':
            result = a * b
        elif operation == '/':
            if b != 0:
                result = a / b
            else:
                result = "Ошибка: деление на ноль"
        
        # Подставляем результат в поле a_value
        if result is not None:
            a_value = str(result)
    
    return render(request, 'calculator.html', {
        'result': result,
        'a_value': a_value,
        'b_value': b_value
    })