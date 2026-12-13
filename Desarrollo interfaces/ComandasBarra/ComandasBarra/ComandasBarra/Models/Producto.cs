using System.Text.Json.Serialization;
using System.Windows.Media;
using CommunityToolkit.Mvvm.ComponentModel;

namespace ComandasBarra.Models;


public partial class Producto : ObservableObject
{
    public string Nombre { get; set; } = string.Empty;
    public decimal Precio { get; set; }
    public string Categoria { get; set; } = string.Empty;
    public string ColorHex { get; set; } = "#64748B";

    // Convierte el código hexadecimal del JSON (ej. "#2563EB") en un pincel Brush para WPF
    [JsonIgnore]
    public Brush ColorCategoria => (Brush)new BrushConverter().ConvertFromString(ColorHex)!;

    // Cantidad pedida: al cambiar notifica también a Subtotal para refrescar las líneas de comanda
    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(Subtotal))]
    private int _cantidad;

    [JsonIgnore]
    public decimal Subtotal => Precio * Cantidad;
}
