from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'
    is_milk = fields.Boolean(string='Est du Lait')
