from django.contrib import admin
from django.contrib import messages
from django.http import HttpResponse 
from django.template.loader import get_template 
from xhtml2pdf import pisa 
from .models import Libro, Perfil, Reserva


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'categoria', 'precio', 'stock', 'fecha_publicacion')
    search_fields = ('titulo', 'autor', 'categoria')
    list_filter = ('categoria', 'fecha_publicacion')
    list_editable = ('precio', 'stock')
    list_per_page = 20


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'telefono', 'direccion')


@admin.action(description='🔄 Marcar como DEVUELTO (Sumar Stock)')
def marcar_como_devuelto(modeladmin, request, queryset):
    actualizados = 0
    for reserva in queryset:
        if reserva.estado == 'PENDIENTE':
            reserva.estado = 'DEVUELTO'
            reserva.save()
            libro = reserva.libro
            libro.stock += reserva.cantidad
            libro.save()
            actualizados += 1
    if actualizados > 0:
        messages.success(request, f"{actualizados} reservas devueltas exitosamente.")


@admin.action(description='📄 Generar Reporte PDF')
def generar_pdf(modeladmin, request, queryset):
 
    template_path = 'core/reporte_pdf.html'
    
    
    context = {'reservas': queryset}
    
   
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reporte_reservas.pdf"'
    
   
    template = get_template(template_path)
    html = template.render(context)
    
   
    pisa_status = pisa.CreatePDF(html, dest=response)
    
    
    if pisa_status.err:
        return HttpResponse('Hubo un error al generar el PDF <pre>' + html + '</pre>')
    
    return response


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'libro', 'cantidad', 'fecha_creacion', 'estado')
    list_filter = ('estado', 'fecha_creacion')
    search_fields = ('nombre', 'libro__titulo')
    actions = [marcar_como_devuelto, generar_pdf] 