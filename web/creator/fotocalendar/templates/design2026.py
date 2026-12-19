from creator.fotocalendar.bo.config import DefaultConfig
from creator.fotocalendar.fotocalendar import FotoCalendar


class Design2026FotoCalendar(FotoCalendar):

    @property
    def _fill_colors(self):
        return ["#F0F0F0", "#E0E0E0", "#D0D0D0"]

    def __init__(self, landscape=False, schedule=False):
        if schedule:
            super().__init__("L", 0, 297, 185)
            self._is_landscape = False
            self._is_schedule = True
        elif landscape:
            super().__init__("L", 0, 186, 210)
            self._is_landscape = True
            self._is_schedule = False

        else:
            super().__init__("P", 0, 210, 180)
            self._is_landscape = False
            self._is_schedule = False
        self.tmargin = 0
        self._font = "NotoSansDisplay"
        
        self._add_font("Pacifico")


    def get_default_config(self, date=None) -> DefaultConfig:
        config = super().get_default_config(date)
        config.show_weeks = self._is_schedule
        config.month_show_year = False
        config.supports_italic = False
        config.month_align = 'C'

        config.table_background_color = "#85ace6"
        config.fonts.month.size = 60 if self._is_landscape else 75
        config.fonts.month.family = "Pacifico"
        config.fonts.month.color = '#C8C8C8'
        config.fonts.weekday.size = 14
        config.fonts.dayname.color = '#FFFFFF'
        config.fonts.dayname.size = 15
        return config

    def _add_text(self, config, matrix):
        pdf = self.fpdf
        config.fonts.month.color = config.table_background_color

        y = 85 if self._is_landscape else self.image_height - 8.7
        pdf.set_y(y)
        self._add_month_name(config)

        line_height = 11.5
        border = 0
        align = "C"
        if self._is_landscape:
            col_width = 13
            pdf.set_margins(self.image_width + 10, 20, 10)
        else:
            if self._is_schedule:
                pdf.add_page()
                y = 0
                col_width = 38
                line_height = 25
                pdf.c_margin = 5
                border = 1
                align = "R"
            else:
                col_width = 25
            pdf.set_margins((pdf.w - 7 * col_width) / 2, 20)

        x = pdf.get_x() + col_width / 2
        for day in self._dayNamesAbbrev:
            self.__draw_text_circle(x, y + 40, day, config)
            x = x + col_width

        pdf.set_y(y + 50)
        weeks = self.__toWeekMatrix(matrix)
        events = []

        for weekId in weeks:
            for dayId in weeks[weekId]:
                day = weeks[weekId][dayId]
                txt = ''
                self._set_font_for_day(day, config)
                if day:
                    txt = day.day
                    if len(day.events) > 0:
                        events.append(day.day + ". " + config.event_serparator.join(day.events))

                fill_color = None

                if day and self._is_schedule:
                    if day.is_saturday:
                        fill_color = self._fill_colors[1]
                    elif day.is_sunday:
                        fill_color = self._fill_colors[2]
                    else:
                        fill_color = self._fill_colors[0]

                with pdf.local_context(line_width=2, draw_color="#ffffff", fill_color=fill_color):
                    pdf.cell(col_width, line_height, txt=txt, border=border, fill=fill_color is not None, align=align, new_y="TOP")

            if config.show_weeks:
                self._set_font(config.fonts.week)
                pdf.cell(col_width, line_height, txt=str(weekId), border=0, align="L", new_y="TOP")

            pdf.ln()

    def _add_schedule(self, config, matrix, col_width, line_height):
        pdf = self.fpdf
        pdf.add_page()
        pdf.set_y(pdf.get_y() + 50)
        for day in range(1, 32):
            events = []
            for weekId in range(1, 7):
                if weekId in matrix and day in matrix[weekId]:
                    dayObj = matrix[weekId][day]
                    if dayObj:
                        events.extend(dayObj.events)

            txt = str(day) + ". " if day <= 31 else ""
            if len(events) > 0:
                txt += config.event_serparator.join(events)
            pdf.cell(col_width, line_height, txt=txt, border='BT' if config.table_border else 0, align="L", new_y="TOP")

    def _add_month_name(self, config):
        y = self.fpdf.get_y() - (45 if self._is_landscape else 1.2)
        x = self.fpdf.w - 10
        if self._is_landscape:
            self.fpdf.set_x(self.image_width)
            super()._add_month_name(config, self.fpdf.w - self.image_width)
        else:
            super()._add_month_name(config)

        # Draw circle with month number
        self._set_font(config.fonts.dayname)
        text = f'{config.date.month:>02}  '
        self.__draw_text_circle(x, y, text, config, 30, 90)

    def __draw_text_circle(self, x, y, text, config, radius=5.5, font_size=None):
        pdf = self.fpdf
        font_size = config.fonts.dayname.size if font_size is None else font_size

        pdf.set_xy(x - radius / 2, y - radius / 2)
        with pdf.local_context(fill_opacity=float(config.table_background_opacity) / 100.0, fill_color=config.table_background_color, font_size_pt=font_size, font_style='B'):
            pdf.circle(x=x, y=y, radius=radius, style="F")
            pdf.cell(w=radius, h=radius, text=text, align='C', border=0, new_x="LMARGIN", new_y="NEXT")

    def __toWeekMatrix(self, monthMatrix):
        weeks = {}
        for day in monthMatrix:
            weekId = monthMatrix[day].week
            if weekId not in weeks:
                weeks[weekId] = self.__emptyWeek()
            dayId = monthMatrix[day].day_of_week
            weeks[weekId][dayId] = monthMatrix[day]

        return weeks

    def __emptyWeek(self):
        return {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 7: None}
