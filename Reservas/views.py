from django.shortcuts import render
from django.db.models import Count, Avg
from django.shortcuts import render, redirect
from .forms import FlightForm
from .models import Flight

def home(request):
    return render(request, 'home.html')  # zona de inicio con 3 enlaces

def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vuelos:listar')  # después de registrar, ir a la lista
    else:
        form = FlightForm()
    return render(request, 'flight_form.html', {'form': form})

def flight_list(request):
    vuelos = Flight.objects.all()  # ya viene ordenado por Meta.ordering (precio)
    return render(request, 'flight_list.html', {'vuelos': vuelos})

def flight_stats(request):
    total_nacionales = Flight.objects.filter(tipo='Nacional').count()
    total_internacionales = Flight.objects.filter(tipo='Internacional').count()
    promedio_nacionales = (
        Flight.objects.filter(tipo='Nacional').aggregate(avg=Avg('precio'))['avg']
    )
    context = {
        'total_nacionales': total_nacionales,
        'total_internacionales': total_internacionales,
        'promedio_nacionales': promedio_nacionales,
    }
    return render(request, 'flight_stats.html', context)
