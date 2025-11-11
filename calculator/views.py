# calculator/views.py
from django.shortcuts import render

def calculate_bmi_value(weight_kg, height_m):
    """Calculates BMI and returns a rounded value and category."""
    if height_m <= 0 or weight_kg <= 0:
        return None, "Invalid input (Height and Weight must be positive)."
    
    try:
        bmi = weight_kg / (height_m ** 2)
        rounded_bmi = round(bmi, 2)
    except:
        return None, "An error occurred during calculation."
    
    # Categorization logic remains the same
    if rounded_bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= rounded_bmi < 25.0:
        category = "Normal weight"
    elif 25.0 <= rounded_bmi < 30.0:
        category = "Overweight"
    else:
        category = "Obesity"
        
    return rounded_bmi, category


def bmi_calculator(request):
    # Initialize variables
    bmi_result = None
    category = None
    error_message = None

    if request.method == 'POST':
        try:
            weight_str = request.POST.get('weight_kg', '')
            height_cm_str = request.POST.get('height_cm', '') # <-- Changed variable name

            if not weight_str or not height_cm_str:
                raise ValueError("Please enter both weight and height.")

            weight_kg = float(weight_str)
            height_cm = float(height_cm_str)

            # *** THE KEY CONVERSION LINE ***
            height_m = height_cm / 100 
            # *******************************
            
            # Calculation and Categorization
            bmi_result, category = calculate_bmi_value(weight_kg, height_m)

        except ValueError as e:
            error_message = str(e)
        except Exception:
            error_message = "An unexpected error occurred. Please check your inputs."

    # Pass data to the template
    context = {
        'bmi_result': bmi_result,
        'category': category,
        'error_message': error_message,
    }
    
    # Render the template
    return render(request, 'calculator/bmi_form.html', context)