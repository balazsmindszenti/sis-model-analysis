import matplotlib.pyplot as plt

from sis_models.analysis.sis_qual_analyzer import SISQualAnalyzer
from sis_models.model.sis_model_params import SISModelParams


class InfectionForcePlotter:
    """
    A class to create a plot of the force of infection.
    """
    def __init__(self, params: SISModelParams):
        """
        Constructor.
        :param SISModelParams params: includes the parameters of the SIS model
        """
        self.params = params

    def get_plot(self, width: int = 5, height: int = 5) -> plt.Figure:
        """
        Construct the plot containing the plot of the force of infection.
        :param int width: width of the figure in inches
        :param int height: height of the figure in inches
        :return plt.Figure: the created figure
        """
        fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(width, height))

        qual_analyzer = SISQualAnalyzer(params=self.params)

        foi_data = qual_analyzer.get_foi_data()

        ax.plot(foi_data['infectious'], foi_data['standard'], c='red',
                label='Standard modell')
        ax.plot(foi_data['infectious'], foi_data['saturated'], c='blue',
                label='Szaturációs modell')

        self.format_foi_graph(fig=fig, ax=ax, half_sat=foi_data['half_sat'])

        fig.tight_layout()

        return fig

    def format_foi_graph(self, fig: plt.Figure, ax: plt.Axes, half_sat: float):
        """
        A method to format the rate of change graph subplot.
        :param plt.Figure fig: the figure to be formatted
        :param plt.Axes ax: the plot to be formatted
        :param float half_sat: the half-saturation point
        """
        fig.suptitle(
            'A fertőzés erejének vizualizálása '
            f'$(\\text{{népesség}} = {self.params.pop}, '
            f'\\beta = {self.params.beta}, '
            f'\\gamma = {self.params.gamma}, '
            f'\\alpha = {self.params.alpha})$,\n'
            f'Félszaturációs pont: {half_sat:.2f}',
            fontsize=12, y=0.98
        )

        ax.set_title(label='Fertőzési erő grafikonja')

        ax.grid(visible=True, color='lightgray')

        ax.set_xlabel('Fertőzők száma')
        ax.set_ylabel('Fertőzés ereje')

        ax.set_xlim(left=0, right=300)
        ax.set_ylim(bottom=0, top=2.2)

        ax.axhline(y=0, c='black', linewidth=1)
        ax.axvline(x=0, c='black', linewidth=1)

        ax.axvline(x=self.params.pop, c='black')
        ax.axvline(x=half_sat, c='lightblue')

        ax.legend()
