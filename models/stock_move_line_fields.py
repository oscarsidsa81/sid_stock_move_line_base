from odoo import api, fields, models

class StockMoveSidLine(models.Model):
    _inherit = "stock.move.line"

    sid_desc_picking = fields.Text(string="Descripción de línea de Albarán", store=True, readonly=True, tracking=True, related="move_id.description_picking")
    item = fields.Char(string="Item", store=True,readonly=True, tracking=True, related="move_id.item")
    move_demanda = fields.Float(string="Demanda", readonly=True, help="Trae el valor demandado de stock.move", related="move_id.product_uom_qty")
    related_purchase = fields.Many2one("purchase.order", string="Compra", store=True, readonly=True, related="move_id.purchase_line_id.order_id")
    proveedor = fields.Many2one("res.partner", string="Proveedor", store=True, readonly=True, related="move_id.purchase_line_id.order_id.partner_id")