"""Phone layout: one switch that the app consults to fit a small, upright screen.

The switch starts ON when the browser says it is a phone or an Android tablet (its "User-Agent" text contains
Mobile, iPhone, iPod or Android) and OFF otherwise. It sits in the sidebar ("Phone layout"), so it can be
changed by hand - for example on an iPad, which identifies itself as a Mac computer.
With it on:
  * the settings move from the sidebar into a fold-out panel at the top of the page;
  * the best times, the month and the Moon events are written as lists in large text;
  * the month chart and the sky chart are drawn at phone size (the sky band in two halves);
  * tables show their most important columns only, as plain tables that wrap long text.
Desktop screens are unchanged.

KEY, PHONE_WORDS, detected(), phone() and input_panel() come from sharedcore/device.py; the help text of the
switch and the list and table helpers below are this app's own.
"""
import html

import streamlit as st

from sharedcore import device as _core
from sharedcore.device import KEY, PHONE_WORDS, detected, input_panel, phone  # noqa: F401


_HELP = ("Fits the app to a phone or small tablet: settings in a panel at the top of the page, "
         "lists in large text and charts drawn at phone size. It switches on by itself on phones "
         "and Android tablets; on an iPad you can switch it on here.")


def switch():
    """The sidebar switch. Call once per run, before anything consults phone()."""
    _core.switch(help=_HELP)


def where_inputs():
    return "in the settings panel at the top" if phone() else "in the sidebar on the left"


def _cell(v):
    if v is None or (isinstance(v, float) and v != v):
        return ""
    if isinstance(v, float):
        return f"{v:g}"
    return str(v)


def html_table(df):
    """A plain table that wraps long text (Streamlit's grid is hard to use with a finger)."""
    head = "".join(f"<th>{html.escape(str(c))}</th>" for c in df.columns)
    rows = "".join("<tr>" + "".join(f"<td>{html.escape(_cell(v))}</td>" for v in rec) + "</tr>"
                   for rec in df.itertuples(index=False))
    return (f"<div class='hp-table-wrap'><table class='hp-table'><thead><tr>{head}</tr></thead>"
            f"<tbody>{rows}</tbody></table></div>")


def table(df, phone_cols=None, **kw):
    """On a computer: Streamlit's interactive table. On a phone: only the listed columns, as a plain table."""
    if phone():
        if phone_cols:
            df = df[[c for c in phone_cols if c in df.columns]]
        st.markdown(html_table(df), unsafe_allow_html=True)
        return
    st.dataframe(df, hide_index=True, width="stretch", **kw)
