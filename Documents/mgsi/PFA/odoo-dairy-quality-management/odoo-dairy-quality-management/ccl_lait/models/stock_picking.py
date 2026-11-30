from odoo import models, fields, exceptions

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    is_milk_reception = fields.Boolean(string='Réception de Lait', default=True)
    
    # --- Champs Transport ---
    truck_number = fields.Char(string='Numéro de la Citerne')
    driver_name = fields.Char(string='Nom du Chauffeur')
    driver_matricule = fields.Char(string='Matricule Chauffeur')
    arrival_time = fields.Datetime(string='Heure d\'arrivée', default=fields.Datetime.now)
    
    announced_volume = fields.Float(string='Volume Annoncé (L)')
    ph_test_result = fields.Selection([('blue', 'Bleu (Accepté)'), ('yellow_green', 'Jaune/Verdâtre (Refusé)')], string='Test pH')
    
    temperature = fields.Float(string='Température (°C)')
    lab_result = fields.Selection([('conforme', 'Conforme'), ('non_conforme', 'Non Conforme')], string='Labo')

    # Cette fonction s'active quand on clique sur "Valider" le bon de réception
    def button_validate(self):
        for picking in self:
            if picking.is_milk_reception:
                if picking.ph_test_result == 'yellow_green':
                    raise exceptions.UserError("Opération bloquée : Test pH refusé !")
                if picking.lab_result == 'non_conforme':
                    raise exceptions.UserError("Opération bloquée : Analyse labo non conforme !")
                if picking.temperature < 2.0 or picking.temperature > 6.0:
                    raise exceptions.UserError("Température anormale (doit être entre 2 et 6°C) !")
                    
        return super(StockPicking, self).button_validate()
