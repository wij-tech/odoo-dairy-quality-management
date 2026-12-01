from odoo import models, fields

class StockLocation(models.Model):
    _inherit = 'stock.location'
    
    is_milk_tank = fields.Boolean(string='Est une Cuve à Lait')
    max_capacity = fields.Float(string='Capacité Maximale (L)')
    current_volume = fields.Float(string='Volume Actuel (L)', compute='_compute_current_volume')

    def _compute_current_volume(self):
        for location in self:
            if location.is_milk_tank:
                # Chercher le lait actuellement stocké dans cette cuve
                quants = self.env['stock.quant'].search([
                    ('location_id', '=', location.id),
                    ('product_id.is_milk', '=', True)
                ])
                location.current_volume = sum(quants.mapped('quantity'))
            else:
                location.current_volume = 0.0
