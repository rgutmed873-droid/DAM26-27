using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;

namespace ComponentesGC;

/// <summary>
/// Cuadro de búsqueda reutilizable con marcador de ayuda, botón de borrado,
/// evento enrutado Buscar y comando BuscarCommand para MVVM.
/// </summary>
public partial class CampoBusqueda : UserControl
{
    public CampoBusqueda()
    {
        InitializeComponent();
    }


    public static readonly DependencyProperty TextoProperty =
        DependencyProperty.Register(
            nameof(Texto),
            typeof(string),
            typeof(CampoBusqueda),
            new FrameworkPropertyMetadata(
                string.Empty,
                FrameworkPropertyMetadataOptions.BindsTwoWayByDefault,
                AlCambiarTexto));

    [Category("Búsqueda")]
    [Description("Texto introducido en el cuadro de búsqueda.")]
    public string Texto
    {
        get => (string)GetValue(TextoProperty);
        set => SetValue(TextoProperty, value);
    }

    public static readonly DependencyProperty TextoMarcadorProperty =
        DependencyProperty.Register(
            nameof(TextoMarcador),
            typeof(string),
            typeof(CampoBusqueda),
            new PropertyMetadata("Buscar..."));

    [Category("Búsqueda")]
    [Description("Texto de ayuda que se muestra cuando el cuadro está vacío.")]
    public string TextoMarcador
    {
        get => (string)GetValue(TextoMarcadorProperty);
        set => SetValue(TextoMarcadorProperty, value);
    }

    // Propiedad de dependencia ICommand para enlazar con un ViewModel (MVVM)
    public static readonly DependencyProperty BuscarCommandProperty =
        DependencyProperty.Register(
            nameof(BuscarCommand),
            typeof(ICommand),
            typeof(CampoBusqueda));

    [Category("Búsqueda")]
    [Description("Comando que se ejecuta al pulsar la tecla Intro.")]
    public ICommand? BuscarCommand
    {
        get => (ICommand?)GetValue(BuscarCommandProperty);
        set => SetValue(BuscarCommandProperty, value);
    }

    public static readonly RoutedEvent BuscarEvent =
        EventManager.RegisterRoutedEvent(
            nameof(Buscar),
            RoutingStrategy.Bubble,
            typeof(RoutedEventHandler),
            typeof(CampoBusqueda));

    public event RoutedEventHandler Buscar
    {
        add => AddHandler(BuscarEvent, value);
        remove => RemoveHandler(BuscarEvent, value);
    }

    // Muestra u oculta el texto de ayuda y el botón '✕' si hay texto en el cuadro de búsqueda
    private static void AlCambiarTexto(DependencyObject d, DependencyPropertyChangedEventArgs e)
    {

        var buscador = (CampoBusqueda)d;
        // Que la caja está vacía muestro true y si tiene texto false
        bool estaVacio = string.IsNullOrEmpty(buscador.Texto);

        // Si está vacío mostramos el texto de ayuda, que hay texto se oculta
        buscador.Marcador.Visibility = estaVacio ? Visibility.Visible : Visibility.Collapsed;
        // Si está vacío oculto el botón X; que hay texto se muestra
        buscador.Borrar.Visibility = estaVacio ? Visibility.Collapsed : Visibility.Visible;
    }

    // Se ejecuta al pulsar Intro en el textbox
    private void Caja_KeyDown(object sender, KeyEventArgs e)
    {
        if (e.Key == Key.Enter)
        {
            // Avisamos mediante el evento enrutado
            RaiseEvent(new RoutedEventArgs(BuscarEvent));

            // Avisamos mediante el comando (MVVM)
            if (BuscarCommand?.CanExecute(Texto) == true)
                BuscarCommand.Execute(Texto);
        }
    }

    // Limpia el texto y devuelve el foco al cuadro de escritura
    private void Borrar_Click(object sender, RoutedEventArgs e)
    {
        Texto = string.Empty;
        Caja.Focus();
    }
}
