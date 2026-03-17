# sid_stock_move_line

## Propósito

Este módulo amplía el modelo `stock.move.line` para incorporar campos relacionados de apoyo operativo y documental en líneas de movimiento de stock. Su objetivo es facilitar la consulta de información relevante del movimiento origen (`stock.move`) y de la compra asociada, evitando duplicidades de lógica en vistas, informes o procesos internos.

La ampliación se realiza mediante campos `related`, mayoritariamente almacenados (`store=True`) y de solo lectura (`readonly=True`), con el fin de hacer visible en la línea de movimiento información que ya existe en el movimiento padre o en el pedido de compra relacionado.

## Modelo ampliado

El módulo hereda el modelo:

- `stock.move.line`

## Campos añadidos

### `sid_desc_picking`

Campo de tipo `Text` relacionado con `move_id.description_picking`.

Su finalidad es exponer en la línea de movimiento la descripción de albarán definida en el movimiento de stock. Se almacena en base de datos y es de solo lectura.

Características:

- tipo: `fields.Text`
- etiqueta: `Descripción de línea de Albarán`
- `related="move_id.description_picking"`
- `store=True`
- `readonly=True`
- `tracking=True`

### `item`

Campo de tipo `Char` relacionado con `move_id.item`.

Su finalidad es mostrar en la línea el identificador o referencia de ítem definido en el movimiento principal. Se almacena y queda disponible para consulta en vistas y exportaciones.

Características:

- tipo: `fields.Char`
- etiqueta: `Item`
- `related="move_id.item"`
- `store=True`
- `readonly=True`
- `tracking=True`

### `move_demanda`

Campo de tipo `Float` relacionado con `move_id.product_uom_qty`.

Permite visualizar en la línea de movimiento la cantidad demandada del movimiento de stock original.

Características:

- tipo: `fields.Float`
- etiqueta: `Demanda`
- `related="move_id.product_uom_qty"`
- `readonly=True`
- ayuda: `Trae el valor demandado de stock.move`

### `related_purchase`

Campo relacional `Many2one` a `purchase.order`, relacionado con `move_id.purchase_line_id.order_id`.

Su finalidad es exponer de forma directa el pedido de compra vinculado al movimiento, cuando exista una línea de compra relacionada.

Características:

- tipo: `fields.Many2one("purchase.order")`
- etiqueta: `Compra`
- `related="move_id.purchase_line_id.order_id"`
- `store=True`
- `readonly=True`

### `proveedor`

Campo relacional `Many2one` a `res.partner`, relacionado con el proveedor del pedido de compra asociado al movimiento.

Su finalidad es mostrar en la línea de stock el proveedor vinculado a la compra origen.

Características:

- tipo: `fields.Many2one("res.partner")`
- etiqueta: `Proveedor`
- `related="move_id.purchase_line_id.order_id.partner_id"`
- `store=True`
- `readonly=True`

## Comportamiento funcional

El módulo no introduce lógica de negocio adicional ni sobreescribe métodos estándar. Su función consiste en enriquecer `stock.move.line` con campos de consulta, apoyándose en relaciones ya existentes en:

- `stock.move`
- `purchase.order.line`
- `purchase.order`
- `res.partner`

Al tratarse principalmente de campos `related`, la consistencia del dato depende de los registros origen. Cuando estos cambian, Odoo recalcula los valores almacenados conforme a la definición del campo.

## Casos de uso

Este módulo resulta útil en escenarios como los siguientes:

- mostrar en las líneas de operación información documental del albarán
- consultar el ítem o referencia del movimiento sin navegar al `stock.move`
- identificar rápidamente la compra origen de una línea
- visualizar el proveedor relacionado desde operaciones de stock
- facilitar filtros, exportaciones o personalizaciones de vistas sobre `stock.move.line`

## Consideraciones técnicas

### Campos almacenados

Los campos `sid_desc_picking`, `item`, `related_purchase` y `proveedor` están definidos con `store=True`. Esto permite su uso más eficiente en búsquedas, dominios, agrupaciones o exportaciones, pero también implica recomputación y almacenamiento en base de datos.

En bases con gran volumen de registros en `stock.move.line`, conviene valorar el impacto de estos campos almacenados durante instalación o actualización del módulo.

### Solo lectura

Todos los campos definidos son de solo lectura. El usuario no debe modificar estos valores directamente desde la línea de movimiento, ya que proceden de registros relacionados.

### Dependencias funcionales

Para que los campos relacionados funcionen correctamente, deben existir y estar disponibles en los modelos de origen los siguientes campos:

- `stock.move.description_picking`
- `stock.move.item`
- `stock.move.product_uom_qty`
- `stock.move.purchase_line_id`
- `purchase.order.line.order_id`
- `purchase.order.partner_id`

## Dependencias

Este módulo requiere, como mínimo, los módulos estándar necesarios para que existan los modelos relacionados:

- `stock`
- `purchase`

Si los campos `description_picking` o `item` han sido definidos en otro módulo personalizado sobre `stock.move`, ese módulo deberá estar instalado previamente o declararse como dependencia.

## Instalación

1. Copiar el módulo en la ruta de addons.
2. Actualizar la lista de aplicaciones.
3. Instalar el módulo desde Apps o mediante línea de comandos.
4. Verificar que los nuevos campos aparecen correctamente en `stock.move.line` si están incluidos en vistas.

## Observaciones

Si este módulo se instala sobre una base de datos con muchas líneas de movimiento históricas, los campos `related` con `store=True` pueden provocar una recomputación inicial significativa. En entornos con limitaciones de memoria, puede ser recomendable revisar si todos los campos almacenados necesitan realmente `store=True`.

## Autoría

Módulo personalizado para ampliación funcional de `stock.move.line`.