

frappe.ui.form.on('Asset Repair', {
    asset(frm) {
        if (frm.doc.asset) {
            // Get Item Group from the selected Asset
            frappe.db.get_value('Asset', frm.doc.asset, 'item_code', (r) => {
                if (r && r.item_code) {
                    frappe.db.get_value('Item', r.item_code, 'item_group', (res) => {
                        if (res && res.item_group) {
                            // Save the item_group temporarily (if needed)
                            frm.item_group = res.item_group;

                            // Set filter for Breakdown Reason field
                            frm.fields_dict.custom_problem_description.get_query = function() {
                                return {
                                    filters: {
                                        item_group: res.item_group
                                    }
                                };
                            };

                        }
                    });
                }
            });
        }
    },
    
    refresh(frm) {
        frm.trigger('asset');
    }    
    
});
