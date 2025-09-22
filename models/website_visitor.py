from odoo import models, fields


class WebsiteTrackExtended(models.Model):
    _inherit = 'website.track'

    action_type = fields.Selection([
        ('visit', 'Visit'),
        ('click', 'Click'),
        ('add_to_cart', 'Add to Cart'),
        ('purchase', 'Purchase')
    ], default='visit', string='Action Type', required=True)

    product_id = fields.Many2one('product.product', string='Product')
    sale_order_id = fields.Many2one('sale.order', string='Sale Order')
    extra_info = fields.Text(string='Extra Info')


class WebsiteVisitorExtended(models.Model):
    _inherit = 'website.visitor'

    add_to_cart_count = fields.Integer('Add to Cart Count', compute='_compute_behavior_stats', store=True)
    purchase_count = fields.Integer('Purchase Count', compute='_compute_behavior_stats', store=True)
    last_product_clicked_id = fields.Many2one('product.product', string='Last Product Clicked')
    last_cart_product_id = fields.Many2one('product.product', string='Last Product Added to Cart')

    def _compute_behavior_stats(self):
        Track = self.env['website.track']
        for visitor in self:
            # Search tracks for this visitor, ordered by visit_datetime
            logs = Track.search(
                [('visitor_id', '=', visitor.id)],
                order='visit_datetime asc'
            )

            # Add-to-cart and purchase counts
            visitor.add_to_cart_count = sum(1 for l in logs if l.action_type == 'add_to_cart')
            visitor.purchase_count = sum(1 for l in logs if l.action_type == 'purchase')

            # Last clicked product
            clicks = logs.filtered(lambda l: l.action_type == 'click')
            visitor.last_product_clicked_id = clicks[-1].product_id if clicks else False

            # Last product added to cart
            carts = logs.filtered(lambda l: l.action_type == 'add_to_cart')
            visitor.last_cart_product_id = carts[-1].product_id if carts else False
