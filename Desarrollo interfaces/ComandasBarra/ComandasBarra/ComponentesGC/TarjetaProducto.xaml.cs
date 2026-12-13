using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;

namespace ComponentesGC;

/// <summary>
/// Control visual que representa un producto de la cafetería con su precio, categoría,
/// selector de cantidad y subtotal calculado automáticamente.
/// </summary>
public partial class TarjetaProducto : UserControl
{
    public TarjetaProducto()
    {
        InitializeComponent();
    }

    
    //NOMBRE
    public static readonly DependencyProperty NombreProperty =
        DependencyProperty.Register(
            nameof(Nombre),
            typeof(string),
            typeof(TarjetaProducto),
            new PropertyMetadata("Producto")); // Valor por defecto

    [Category("Producto")]
    [Description("Nombre del producto mostrado en la tarjeta.")]
    public string Nombre
    {
        get => (string)GetValue(NombreProperty);
        set => SetValue(NombreProperty, value);
    }

   

    // PRECIO (por defecto 0)
    public static readonly DependencyProperty PrecioProperty =
        DependencyProperty.Register(
            nameof(Precio),
            typeof(decimal),
            typeof(TarjetaProducto),
            new PropertyMetadata(0m, AlCambiarPrecioOCantidad),
            valor => (decimal)valor >= 0m);

    [Category("Producto")]
    [Description("Precio unitario del producto en euros (no puede ser negativo).")]
    public decimal Precio
    {
        get => (decimal)GetValue(PrecioProperty);
        set => SetValue(PrecioProperty, value);
    }

    // COLOR DE CATEGORÍA (por defecto gris)
    public static readonly DependencyProperty ColorCategoriaProperty =
        DependencyProperty.Register(
            nameof(ColorCategoria),
            typeof(Brush),
            typeof(TarjetaProducto),
            new PropertyMetadata(Brushes.Gray)); // Gris por defecto

    [Category("Producto")]
    [Description("Color identificativo de la categoría del producto.")]
    public Brush ColorCategoria
    {
        get => (Brush)GetValue(ColorCategoriaProperty);
        set => SetValue(ColorCategoriaProperty, value);
    }


    // CANTIDAD (por defecto 0, no puede ser negativa)
    public static readonly DependencyProperty CantidadProperty =
        DependencyProperty.Register(
            nameof(Cantidad),
            typeof(int),
            typeof(TarjetaProducto),
            new FrameworkPropertyMetadata(
                0,
                FrameworkPropertyMetadataOptions.BindsTwoWayByDefault,
                AlCambiarPrecioOCantidad));

    [Category("Producto")]
    [Description("Cantidad pedida del producto.")]
    public int Cantidad
    {
        get => (int)GetValue(CantidadProperty);
        set => SetValue(CantidadProperty, value);
    }


    // SUBTOTAL(solo lectura, calculado automáticamente como Precio × Cantidad)
    private static readonly DependencyPropertyKey SubtotalKey =
        DependencyProperty.RegisterReadOnly(
            nameof(Subtotal),
            typeof(decimal),
            typeof(TarjetaProducto),
            new PropertyMetadata(0m));

    
    public static readonly DependencyProperty SubtotalProperty = SubtotalKey.DependencyProperty;

    [Category("Producto")]
    [Description("Importe total de la línea (Precio × Cantidad). Solo lectura.")]
    public decimal Subtotal => (decimal)GetValue(SubtotalProperty);


    // Callback compartido por Precio y Cantidad: mantiene Subtotal siempre actualizado
    private static void AlCambiarPrecioOCantidad(DependencyObject d, DependencyPropertyChangedEventArgs e)
    {
        var tarjeta = (TarjetaProducto)d;
        tarjeta.SetValue(SubtotalKey, tarjeta.Precio * tarjeta.Cantidad);
    }
}
