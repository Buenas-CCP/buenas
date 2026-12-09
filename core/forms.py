from django import forms


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            if isinstance(
                widget,
                (
                    forms.RadioSelect,
                    forms.CheckboxInput,
                    forms.CheckboxSelectMultiple,
                ),
            ):
                css_class = "form-check-input"
            elif isinstance(widget, forms.Select):
                css_class = "form-select"
            else:
                css_class = "form-control"

            existing_classes = widget.attrs.get("class", "").split()
            if css_class not in existing_classes:
                existing_classes.append(css_class)
            widget.attrs["class"] = " ".join(existing_classes)

    def full_clean(self):
        super().full_clean()
        for field_name in self.errors:
            if field_name not in self.fields:
                continue
            widget = self.fields[field_name].widget
            css_classes = widget.attrs.get("class", "").split()
            if "is-invalid" not in css_classes:
                css_classes.append("is-invalid")
            widget.attrs["class"] = " ".join(css_classes)
