"""Biodynamic Gardening Calendar's settings for sharedcore (the app's identity stays in the app's own modules)."""
from sharedcore.appspec import AppSpec

SPEC = AppSpec(
    app='Biodynamic Gardening Calendar', slug='biodynamic', prefix='BIODYNAMIC', port=8502,
    install_folder='BiodynamicHouseplantCalendar', data_folder='BiodynamicGardeningCalendar',
    icon=r'assets\houseplant_icon.ico', shortcut='Biodynamic Gardening Calendar.lnk',
    old_shortcuts=('Biodynamic Houseplant Calendar.lnk',),
    clear_title='', clear_text='',
)
