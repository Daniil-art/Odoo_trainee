/** @odoo-module **/

import { registry } from "@web/core/registry";
import { X2ManyField, x2ManyField } from "@web/views/fields/x2many/x2many_field";

// Create custom widget, inheriting from the standard
export class SingleLineX2Many extends X2ManyField {
    // In OWL, components do not directly affect the DOM; use classes.
}

// Registering a widget
registry.category("fields").add("single_line_o2m", {
    ...x2ManyField,
    component: SingleLineX2Many,
    // Add a unique class marker to the entire field
    additionalClasses: ["o_single_line_widget"],
});