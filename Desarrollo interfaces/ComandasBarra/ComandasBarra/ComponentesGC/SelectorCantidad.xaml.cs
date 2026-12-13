using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;

namespace ComponentesGC;

/// <summary>
/// Control visual que permite seleccionar una cantidad entera entre un mínimo y un máximo.
/// </summary>
public partial class SelectorCantidad : UserControl
{
    public SelectorCantidad()
    {
        InitializeComponent();
        // Cuando se inicia desactiva el botón (-) si el valor es el mínimo
        ActualizarBotones();
    }

    

    // Propiedad VALOR (enlazable en dos sentidos)
    public static readonly DependencyProperty ValorProperty =
        DependencyProperty.Register(
            nameof(Valor),
            typeof(int),
            typeof(SelectorCantidad),
            new FrameworkPropertyMetadata(
                0, // Valor por defecto
                FrameworkPropertyMetadataOptions.BindsTwoWayByDefault,
                AlCambiarValor,   // Que hacer cuando el valor cambia
                CorregirValor));  // Cómo ajustar el valor si se sale de rango

    [Category("Selector")]
    [Description("Cantidad actual seleccionada.")]
    public int Valor
    {
        
        get => (int)GetValue(ValorProperty);
        set => SetValue(ValorProperty, value);
    }


    // Propiedad MINIMO (rechazo los negativos).
    public static readonly DependencyProperty MinimoProperty =
        DependencyProperty.Register(
            nameof(Minimo),
            typeof(int),
            typeof(SelectorCantidad),
            new FrameworkPropertyMetadata(0, AlCambiarLimite),
            valor => (int)valor >= 0);

    [Category("Selector")]
    [Description("Valor mínimo permitido (no puede ser negativo).")]
    public int Minimo
    {
        get => (int)GetValue(MinimoProperty);
        set => SetValue(MinimoProperty, value);
    }


    // Propiedad MAXIMO (debe ser mayor que 0).
    public static readonly DependencyProperty MaximoProperty =
        DependencyProperty.Register(
            nameof(Maximo),
            typeof(int),
            typeof(SelectorCantidad),
            new FrameworkPropertyMetadata(10, AlCambiarLimite),
            valor => (int)valor > 0);

    [Category("Selector")]
    [Description("Valor máximo permitido (debe ser mayor que 0).")]
    public int Maximo
    {
        get => (int)GetValue(MaximoProperty);
        set => SetValue(MaximoProperty, value);
    }

    // EVENTO ENRUTADO BUBBLE 
    public static readonly RoutedEvent CantidadCambiadaEvent =
        EventManager.RegisterRoutedEvent(
            nameof(CantidadCambiada),
            RoutingStrategy.Bubble,
            typeof(RoutedPropertyChangedEventHandler<int>),
            typeof(SelectorCantidad));

    public event RoutedPropertyChangedEventHandler<int> CantidadCambiada
    {
        add => AddHandler(CantidadCambiadaEvent, value);
        remove => RemoveHandler(CantidadCambiadaEvent, value);
    }


    /// <summary>
    /// Vuelve a poner el selector al valor mínimo.
    /// </summary>
    public void Reiniciar() => Valor = Minimo;


    // Recorta el valor para que no sea menor que Minimo ni mayor que Maximo.
    private static object CorregirValor(DependencyObject d, object valor)
    {
        var selector = (SelectorCantidad)d;
        int limiteSuperior = Math.Max(selector.Minimo, selector.Maximo);
        return Math.Clamp((int)valor, selector.Minimo, limiteSuperior);
    }

    // Se ejecuta cuando se cambiar Valor
    private static void AlCambiarValor(DependencyObject d, DependencyPropertyChangedEventArgs e)
    {
        var selector = (SelectorCantidad)d;

        // 1. Actualizamos si los botones (-) y (+) deben estar activos o desactivados
        selector.ActualizarBotones();

        // 2. Lanzamos el evento enrutado con el valor anterior y el nuevo
        selector.RaiseEvent(new RoutedPropertyChangedEventArgs<int>(
            (int)e.OldValue,
            (int)e.NewValue,
            CantidadCambiadaEvent));
    }

    // Si cambia Minimo o Maximo, vuelve a corregio el Valor
    private static void AlCambiarLimite(DependencyObject d, DependencyPropertyChangedEventArgs e)
    {
        var selector = (SelectorCantidad)d;
        selector.CoerceValue(ValorProperty);
        selector.ActualizarBotones();
    }

    // Desactiva (-) al llegar al mínimo y (+) al llegar al máximo
    private void ActualizarBotones()
    {
        BtnMenos.IsEnabled = Valor > Minimo;
        BtnMas.IsEnabled = Valor < Maximo;
    }

    private void BtnMenos_Click(object sender, RoutedEventArgs e) => Valor--;

    private void BtnMas_Click(object sender, RoutedEventArgs e) => Valor++;

    
}
