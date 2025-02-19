from django import template

register = template.Library()


@register.filter
def format_currency(value):
    return f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@register.filter(name="attr")
def attr(field, css):
    attrs = {}
    definition = css.split(",")
    for d in definition:
        if ":" not in d:
            attrs["class"] = d
        else:
            key, val = d.split(":")
            attrs[key] = val
    return field.as_widget(attrs=attrs)
