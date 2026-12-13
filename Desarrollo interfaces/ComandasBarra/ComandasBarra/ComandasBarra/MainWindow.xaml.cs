using System.ComponentModel;
using System.IO;
using System.Text.Json;
using System.Windows;
using ComandasBarra.Models;
using ComandasBarra.ViewModels;

namespace ComandasBarra;

public partial class MainWindow : Window
{
    // Objeto sencillo para guar en JSON los comensales y cantidad pedida
    private record EstadoComanda(int Comensales, Dictionary<string, int> Cantidades);

    // Ruta en %AppData%\ComandasBarra\estado.json (nunca en la carpeta del ejecutable)
    private static readonly string RutaEstado = Path.Combine(
        Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData),
        "ComandasBarra",
        "estado.json");

    private readonly MainViewModel _vm = new();

    // Evita registrar movimientos automáticos al cargar el estado inicial o al pulsar "Nueva comanda"
    private bool _ignorarRegistro;

    public MainWindow()
    {
        InitializeComponent();
        DataContext = _vm;
    }

    // Manejador único que captura el evento Bubble CantidadCambiada de cualquier tarjeta de la carta
    private void Carta_CantidadCambiada(object sender, RoutedPropertyChangedEventArgs<int> e)
    {
        // Si estamos cargando desde JSON, vaciando comanda o filtrando, no añadimos línea al registro
        if (_ignorarRegistro || _vm.EstaFiltrando) return;

        // e.OriginalSource es el SelectorCantidad que lanzó el evento; su DataContext es el Producto
        if (e.OriginalSource is FrameworkElement origen &&
            origen.IsLoaded &&
            origen.DataContext is Producto producto)
        {
            string hora = DateTime.Now.ToString("HH:mm");
            _vm.Registros.Insert(0, $"{hora} · {producto.Nombre}: {e.OldValue} → {e.NewValue}");
        }
    }

    // Pone todas las cantidades a 0, borra el registro y reinicia comensales con un mínimo de 1
    private void NuevaComanda_Click(object sender, RoutedEventArgs e)
    {
        _ignorarRegistro = true;
        try
        {
            foreach (var producto in _vm.Productos)
                producto.Cantidad = 0;

            _vm.Registros.Clear();
            SelectorComensales.Reiniciar();
        }
        finally
        {
            _ignorarRegistro = false;
        }
    }

    // Guarda el estado de la comanda en %AppData% al cerrar la ventana
    private void Ventana_Closing(object? sender, CancelEventArgs e)
    {
        Directory.CreateDirectory(Path.GetDirectoryName(RutaEstado)!);

        var cantidades = _vm.Productos
            .Where(p => p.Cantidad > 0)
            .ToDictionary(p => p.Nombre, p => p.Cantidad);

        var estado = new EstadoComanda(SelectorComensales.Valor, cantidades);
        File.WriteAllText(RutaEstado, JsonSerializer.Serialize(estado));
    }

    // Recupera la comanda en curso al abrir la aplicación; si el JSON está dañado, arranca sin fallar
    private void Ventana_Loaded(object sender, RoutedEventArgs e)
    {
        if (!File.Exists(RutaEstado)) return;

        try
        {
            var estado = JsonSerializer.Deserialize<EstadoComanda>(File.ReadAllText(RutaEstado));
            if (estado is null) return;

            _ignorarRegistro = true;
            SelectorComensales.Valor = estado.Comensales;

            foreach (var producto in _vm.Productos)
            {
                if (estado.Cantidades.TryGetValue(producto.Nombre, out int cantidadGuardada))
                    producto.Cantidad = cantidadGuardada;
            }
        }
        catch
        {
            // Si el archivo está corrupto o ilegible, ignoramos el error para que la app arranque vacía
        }
        finally
        {
            _ignorarRegistro = false;
        }
    }
}
