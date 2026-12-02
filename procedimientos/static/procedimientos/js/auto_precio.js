document.addEventListener('DOMContentLoaded', function () {
    function actualizarFila(row) {
        const selectProducto = row.querySelector('select[name$="-producto"]');
        const inputCantidad = row.querySelector('input[name$="-cantidad"]');
        const inputPrecio = row.querySelector('input[name$="-precio_actual"]');
        const celdaSubtotal = row.querySelector('.field-ver_subtotal p');

        if (!selectProducto || !inputPrecio) return;

        inputPrecio.readOnly = true;
        inputPrecio.style.backgroundColor = '#e9ecef';

        function calcularSubtotal() {
            const cant = parseFloat(inputCantidad.value) || 0;
            const prec = parseFloat(inputPrecio.value) || 0;
            if (celdaSubtotal) {
                celdaSubtotal.textContent = 'Q ' + (cant * prec).toFixed(2);
            }
        }

        selectProducto.addEventListener('change', function () {
            const productoId = this.value;
            if (!productoId) {
                inputPrecio.value = '';
                calcularSubtotal();
                return;
            }
            fetch(`/admin/procedimientos/venta/api/precio-producto/${productoId}/`)
                .then(response => response.json())
                .then(data => {
                    inputPrecio.value = data.precio;
                    calcularSubtotal();
                });
        });

        if (inputCantidad) {
            inputCantidad.addEventListener('input', calcularSubtotal);
        }
    }

    document.querySelectorAll('.dynamic-detalles').forEach(actualizarFila);

    document.addEventListener('formset:added', function (event) {
        actualizarFila(event.target);
    });
});