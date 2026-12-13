using System.Collections.ObjectModel;
using System.ComponentModel;
using System.IO;
using System.Text.Json;
using System.Windows.Data;
using ComandasBarra.Models;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace ComandasBarra.ViewModels;


public partial class MainViewModel : ObservableObject
{
    private static readonly JsonSerializerOptions OpcionesJson = new()
    {
        PropertyNameCaseInsensitive = true
    };

    // Colecciones enlazadas a la interfaz
    public ObservableCollection<Producto> Productos { get; } = [];
    public ObservableCollection<Producto> LineasComanda { get; } = [];
    public ObservableCollection<string> Registros { get; } = [];

    // Vista filtrable sobre Productos (permite filtrar sin borrar datos originales)
    public ICollectionView VistaProductos { get; }

    [ObservableProperty]
    private string _textoBusqueda = string.Empty;

    [ObservableProperty]
    private string _infoFiltro = string.Empty;

    [ObservableProperty]
    private decimal _totalComanda;

    [ObservableProperty]
    private int _totalUnidades;

    // Evita que se registren movimientos falsos
    public bool EstaFiltrando { get; private set; }

    public MainViewModel()
    {
        CargarCartaDesdeJson();

        // Obtenemos la vista por defecto de la colección y le asignamos nuestro método de filtro
        VistaProductos = CollectionViewSource.GetDefaultView(Productos);
        VistaProductos.Filter = FiltrarProducto;
    }

    // Lee Data/carta.json y añade los productos a la colección
    private void CargarCartaDesdeJson()
    {
        string ruta = Path.Combine(AppContext.BaseDirectory, "Data", "carta.json");
        if (!File.Exists(ruta)) return;

        var lista = JsonSerializer.Deserialize<List<Producto>>(File.ReadAllText(ruta), OpcionesJson) ?? [];
        foreach (var producto in lista)
        {
            // Cuando cambia la cantidad de cualquier producto, recalculamos líneas y total
            producto.PropertyChanged += (_, e) =>
            {
                if (e.PropertyName == nameof(Producto.Cantidad))
                    RecalcularComanda();
            };
            Productos.Add(producto);
        }
    }

    // Filtra buscando tanto el nombre del producto como la categoría
    private bool FiltrarProducto(object obj)
    {
        if (obj is not Producto producto) return false;

        string filtro = TextoBusqueda.Trim();
        if (string.IsNullOrEmpty(filtro)) return true;

        return producto.Nombre.Contains(filtro, StringComparison.CurrentCultureIgnoreCase) ||
               producto.Categoria.Contains(filtro, StringComparison.CurrentCultureIgnoreCase);
    }

    // Genera BuscarCommand para enlazarlo con CampoBusqueda
    [RelayCommand]
    private void Buscar(string? texto)
    {
        EstaFiltrando = true;
        try
        {
            TextoBusqueda = texto ?? string.Empty;
            VistaProductos.Refresh();

            string filtro = TextoBusqueda.Trim();
            int visibles = VistaProductos.Cast<object>().Count();
            InfoFiltro = string.IsNullOrEmpty(filtro)
                ? string.Empty
                : $"{visibles} resultado(s) para «{filtro}»";
        }
        finally
        {
            EstaFiltrando = false;
        }
    }

    // Actualiza la lista de productos pedidos (> 0 uds.).
    public void RecalcularComanda()
    {
        LineasComanda.Clear();
        foreach (var p in Productos.Where(x => x.Cantidad > 0))
            LineasComanda.Add(p);

        TotalUnidades = LineasComanda.Sum(x => x.Cantidad);
        TotalComanda = LineasComanda.Sum(x => x.Subtotal);
    }
}
