from creator.fotocalendar.bo.config import DefaultConfig
from creator.fotocalendar.templates.landscape import LandscapeFotoCalendar


class FadeoutFotoCalendar(LandscapeFotoCalendar):
    
    def __init__(self, is_fadeout: bool = True):
        super().__init__(False, "P", 0, 210, 297)
        self.tmargin = 0
        self._is_fadeout = is_fadeout
        self._add_font("ArchitectsDaughter")

    def get_default_config(self, date=None) -> DefaultConfig:
        config = super().get_default_config(date)
        config.month_align = 'R'
        config.supports_events = False

        config.table_border = False
        config.month_show_year = False
        config.fonts.month.size = 50
        config.fonts.month.color = '#000000'
        config.fonts.month.family = 'ArchitectsDaughter'
        return config

    def _add_table_background(self, config, x, y, w, h):
        pdf = self.fpdf
        if self._is_fadeout:
            pdf.image('files/images/fadeout.png', x=0, y=230, w=pdf.epw)
        else:
           with pdf.local_context(
                fill_opacity=float(config.table_background_opacity) / 100.0,
                stroke_opacity=0,
                fill_color=config.table_background_color,
            ):
                pdf.rect(
                    0,
                    255,
                    self.fpdf.epw,
                    self.fpdf.eph - 255,
                    style="F",
                )

    def _add_month_name(self, config):
        self.fpdf.set_y(260)
        super()._add_month_name(config, self.fpdf.epw - 10)

    def _add_days(self, matrix, x, y, width, config):
        super()._add_days(matrix, x + 10, 280, width - 20, config)
