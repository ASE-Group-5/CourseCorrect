"""Shared look and feel: global styles and the loading indicator."""

from collections.abc import Iterator
from contextlib import contextmanager

import streamlit as st

STYLES = """
<style>
.cc-loader {
    display: flex;
    justify-content: center;
    padding: 1.5rem 0;
}
.cc-loader-ring {
    width: 2.75rem;
    height: 2.75rem;
    border-radius: 50%;
    border: 0.3rem solid rgba(79, 70, 229, 0.18);
    border-top-color: #4F46E5;
    animation: cc-spin 0.8s linear infinite;
}
@keyframes cc-spin {
    to { transform: rotate(360deg); }
}
@media (prefers-reduced-motion: reduce) {
    .cc-loader-ring { animation-duration: 2.4s; }
}
.cc-visually-hidden {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    white-space: nowrap;
}

[data-testid="stMain"] [data-testid="stMainBlockContainer"] {
    max-width: 64rem;
    padding-top: 3.5rem;
}

[data-testid="stElementContainer"]:has(.cc-cookie-sync) {
    display: none;
}

/* Page background and header */
[data-testid="stApp"] {
    background:
        radial-gradient(60rem 22rem at 85% -6rem, rgba(99, 102, 241, 0.12), transparent 70%),
        radial-gradient(40rem 18rem at 10% -8rem, rgba(56, 189, 248, 0.10), transparent 70%),
        #F4F6FB;
}
[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(180deg, #111A3A 0%, #17224D 100%);
}
[data-testid="stSidebarHeader"]::before {
    content: "CourseCorrect";
    display: flex;
    align-items: center;
    height: 2.1rem;
    padding-left: 2.6rem;
    margin-left: 0.6rem;
    background: url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%236366F1'/%3E%3Cstop offset='1' stop-color='%238B5CF6'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='32' height='32' rx='8' fill='url(%23g)'/%3E%3Cg fill='none' stroke='white' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='8' y='9' width='16' height='15' rx='2.5'/%3E%3Cpath d='M8 14h16M12 7v4M20 7v4M13 19l2 2 4-4'/%3E%3C/g%3E%3C/svg%3E") no-repeat left center / 2.1rem;
    color: #FFFFFF;
    font-family: "Plus Jakarta Sans", sans-serif;
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: -0.01em;
    white-space: nowrap;
}
[data-testid="stSidebarNav"] {
    padding-top: 0.75rem;
}
[data-testid="stSidebarNavLink"] {
    border-radius: 0.6rem;
    padding: 0.5rem 0.85rem;
    margin: 0.1rem 0;
    transition: background-color 0.15s ease;
}
[data-testid="stSidebarNavLink"]:hover {
    background: rgba(255, 255, 255, 0.07);
}
[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(129, 140, 248, 0.18);
    box-shadow: inset 3px 0 0 #818CF8;
}
[data-testid="stSidebarNavLink"][aria-current="page"] p {
    color: #FFFFFF;
    font-weight: 600;
}
[data-testid="stSidebarNavLinkContainer"]:has(a[href$="/logout"]) {
    margin-top: 1rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
}

/* Headings */
[data-testid="stMain"] h1 {
    letter-spacing: -0.025em;
    padding-bottom: 0.25rem;
}
[data-testid="stMain"] h1::after {
    content: "";
    display: block;
    width: 3rem;
    height: 0.3rem;
    margin-top: 0.6rem;
    border-radius: 1rem;
    background: linear-gradient(90deg, #4F46E5, #8B5CF6, #38BDF8);
}
[data-testid="stMain"] h2,
[data-testid="stMain"] h3 {
    letter-spacing: -0.015em;
}

/* Cards: forms, bordered containers, tables and expanders */
[data-testid="stForm"],
[data-testid="stMain"] [data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"],
[data-testid="stExpander"] details {
    background: #FFFFFF;
    border: 1px solid #E5E9F2;
    border-radius: 0.9rem;
    box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 20px rgba(16, 24, 40, 0.05);
}
[data-testid="stForm"] {
    padding: 1.6rem 1.6rem 1.1rem;
}
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #FFFFFF;
    border-radius: 0.9rem;
    box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 6px 20px rgba(16, 24, 40, 0.05);
    overflow: hidden;
}

/* Inputs */
[data-testid="stTextInputRootElement"],
[data-testid="stTextAreaRootElement"],
[data-testid="stNumberInputContainer"],
[data-testid="stSelectbox"] [role="group"] {
    background-color: #FFFFFF;
}

/* Buttons */
[data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-primaryFormSubmit"] {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
    border: none;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.30);
    font-weight: 600;
    padding-left: 1.2rem;
    padding-right: 1.2rem;
    transition: transform 0.12s ease, box-shadow 0.12s ease;
}
[data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-primaryFormSubmit"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.38);
}
[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-secondaryFormSubmit"] {
    background: #FFFFFF;
    font-weight: 500;
}
[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
    border-color: #4F46E5;
    color: #4F46E5;
}

/* Tabs as a segmented control */
[data-testid="stTabs"] [role="tablist"] {
    gap: 0.25rem;
    padding: 0.3rem;
    width: fit-content;
    background: #E9ECF5;
    border: none;
    border-radius: 0.75rem;
    box-shadow: none;
}
[data-testid="stTab"] {
    padding: 0.4rem 1rem;
    border: none;
    border-radius: 0.55rem;
}
[data-testid="stTab"][aria-selected="true"] {
    background: #FFFFFF;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.12);
}
[data-testid="stTab"] > div:not([data-testid]),
[data-testid="stTabs"] [role="tablist"]::after {
    display: none;
}

/* Alerts */
[data-testid="stAlertContainer"] {
    border-radius: 0.75rem;
}

@media (prefers-reduced-motion: reduce) {
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-primaryFormSubmit"] {
        transition: none;
    }
}
</style>
"""

# More specific than the site-wide width above, so it wins on pages that use it.
NARROW_PAGE = """
<style>
[data-testid="stApp"] [data-testid="stMain"] [data-testid="stMainBlockContainer"] {
    max-width: 30rem;
    padding-top: 5rem;
}
[data-testid="stApp"] [data-testid="stMain"] [data-testid="stMainBlockContainer"]::before {
    content: "Course scheduling, simplified";
    display: inline-block;
    width: fit-content;
    margin-bottom: 0.75rem;
    padding: 0.3rem 0.8rem;
    border-radius: 999px;
    background: rgba(79, 70, 229, 0.10);
    color: #4338CA;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.02em;
}
</style>
"""

LOADER = (
    '<div class="cc-loader" role="status">'
    '<div class="cc-loader-ring"></div>'
    '<span class="cc-visually-hidden">Loading</span>'
    "</div>"
)


def apply_styles() -> None:
    """Add the site-wide styles. Call once per run, before any page."""
    st.html(STYLES)


def narrow_page() -> None:
    """Use a narrow, centered column (for short forms like login)."""
    st.html(NARROW_PAGE)


@contextmanager
def loading() -> Iterator[None]:
    """Show a spinning loader while the block runs (e.g. a backend call)."""
    placeholder = st.empty()
    placeholder.markdown(LOADER, unsafe_allow_html=True)
    try:
        yield
    finally:
        placeholder.empty()
