import matplotlib.pyplot as plt
import numpy as np

from sis_models.analysis.sis_qual_analyzer import SISQualAnalyzer
from sis_models.analysis.sis_quant_analyzer import SISQuantAnalyzer
from sis_models.model.sis_model_params import SISModelParams


class SISPlotter:
    """
    A class to create four plots: one for the standard model (direction field
    and solution), one for the saturated model (direction field and solution),
    one shared plot for the rate of change graphs of both models, and a
    bifurcation diagram.
    """
    def __init__(self, params: SISModelParams):
        """
        Constructor.
        :param SISModelParams params: includes the parameters of the SIS model
        """
        self.params = params

    def get_subplots(self,
                     title: str = ('SIS modellek elemzése megegyező '
                                   'parametrizációval'),
                     width: int = 8, height: int = 8) -> plt.Figure:
        """
        Construct the final plot containing the subplots.
        :param str title: the title of the graph
        :param int width: width of the figure in inches
        :param int height: height of the figure in inches
        :return plt.Figure: the created figure
        """
        fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(width, height))

        self.format_figure(title=title, fig=fig, axes=axes)

        # Qualitative analysis
        qual_analyzer = SISQualAnalyzer(params=self.params)

        # Creating direction fields
        dir_field = qual_analyzer.get_direction_field(t_max=self.params.t_max)

        self.create_dir_field_standard(ax=axes[0, 0], dir_field=dir_field)
        self.create_dir_field_saturated(ax=axes[0, 1], dir_field=dir_field)

        # Creating rate of change graph
        derivs = qual_analyzer.calc_derivatives()
        self.create_roc_graph(ax=axes[1, 0], derivs=derivs)

        # Plot of beta = gamma on the bifurcation plot
        self.create_bifurcation_diagram(ax=axes[1, 1])

        # Quantitative analysis
        quant_analyzer = SISQuantAnalyzer(params=self.params)

        # Plotting solutions on direction fields
        std_sol = quant_analyzer.get_numerical_solution(
            model='standard', init_infs=self.params.init_infs,
            t_max=self.params.t_max
        )
        sat_sol = quant_analyzer.get_numerical_solution(
            model='saturated', init_infs=self.params.init_infs,
            t_max=self.params.t_max
        )

        axes[0, 0].plot(std_sol['time_vector'], std_sol['solution_vector'][0],
                        c='darkred', label='Standard modell megoldása')
        axes[0, 1].plot(sat_sol['time_vector'], sat_sol['solution_vector'][0],
                        c='darkblue', label='Szaturációs modell megoldása')

        fig.tight_layout()

        return fig

    def format_figure(self, title: str, fig: plt.Figure, axes: plt.Axes):
        """
        A method to complete the formatting of the whole figure.
        :param str title: the suptitle of the figure
        :param plt.Figure fig: the figure to be formatted
        :param plt.Axes axes: the axes on the figure
        """
        r_0 = self.params.beta / self.params.gamma
        growth_rate = self.params.beta - self.params.gamma

        fig.suptitle(
            f'{title}\n '
            f'$(\\text{{népesség}} = {self.params.pop}, '
            f'\\text{{kezdeti fertőzöttek száma}} = {self.params.init_infs}, '
            f'\\text{{maximális idő}} = {self.params.t_max}, '
            f'\\beta = {self.params.beta}, '
            f'\\gamma = {self.params.gamma}, '
            f'\\alpha = {self.params.alpha})$,\n'
            f'$\\mathcal{{R}}_0 = {r_0:.2f}$ (alap reprodukciós szám), '
            f'$r = {growth_rate:.2f}$ (szaporodási ráta).',
            fontsize=12, y=0.98
        )

    def create_dir_field_standard(self, ax: plt.Axes,
                                  dir_field: dict[str, np.ndarray]):
        """
        A method to create and format the standard direction field subplot.
        :param plt.Axes ax: the subplot to be formatted
        :param dict[str, np.ndarray] dir_field: the direction field to plot
        """
        ax.quiver(dir_field['time_vector'], dir_field['infectious'],
                  dir_field['dt_standard'], dir_field['di_standard'],
                  color='red', scale=25)

        endemic_eqb = (self.params.pop
                       * (1 - self.params.gamma / self.params.beta))

        ax.axhline(y=endemic_eqb, c='pink')

        ax.set_title(
            f'Standard modell iránymezője,\negy. helyz.: {int(endemic_eqb)}'
        )

        ax.set_xlim(0, self.params.t_max)
        ax.set_ylim(0, self.params.pop)

        ax.set_xlabel('Idő')
        ax.set_ylabel('Fertőzők száma')

    def create_dir_field_saturated(self, ax: plt.Axes,
                                   dir_field: dict[str, np.ndarray]):
        """
        A method to create and format the saturated direction field subplot.
        :param plt.Axes ax: the subplot to be formatted
        :param dict[str, np.ndarray] dir_field: the direction field to plot
        """
        ax.quiver(dir_field['time_vector'], dir_field['infectious'],
                  dir_field['dt_saturated'], dir_field['di_saturated'],
                  color='blue', scale=25)

        endemic_eqb = (
            (self.params.beta - self.params.gamma) * self.params.pop
            / (self.params.alpha * self.params.gamma + self.params.beta)
        )

        ax.axhline(y=endemic_eqb, c='lightblue')

        ax.set_title(
            f'Szaturációs modell iránymezője,\negy. helyz.: {int(endemic_eqb)}'
        )

        ax.set_xlim(0, self.params.t_max)
        ax.set_ylim(0, self.params.pop)

        ax.set_xlabel('Idő')
        ax.set_ylabel('Fertőzők száma')

    @staticmethod
    def create_roc_graph(ax: plt.Axes, derivs: dict[str, np.ndarray]):
        """
        A method to create and format the rate of change graph subplot.
        :param plt.Axes ax: the subplot to be formatted
        :param dict[str, np.ndarray] derivs: the rate of change values to plot
        """
        ax.plot(derivs['infectious'], derivs['standard'], c='red',
                label='Standard modell')
        ax.plot(derivs['infectious'], derivs['saturated'], c='blue',
                label='Szaturációs modell')

        ax.set_title('Változási ráta grafikonja')

        ax.grid(visible=True, color='lightgray')

        ax.set_xlabel('Fertőzők száma')
        ax.set_ylabel('Fertőzők számanak változási rátája')

        ax.ticklabel_format(style='sci', axis='x', scilimits=(0, 5))

        ax.axhline(y=0, c='black', linewidth=1)

        ax.legend()

    def create_bifurcation_diagram(self, ax: plt.Axes):
        """
        A method to create and format the bifurcation diagram.
        :param plt.Axes ax: the subplot to be formatted
        """
        axis_max = max(3, self.params.beta + 1, self.params.gamma + 1)
        bifur_plot = np.linspace(start=0, stop=axis_max)

        ax.plot(bifur_plot, bifur_plot, c='darkgreen',
                label='$\\beta = \\gamma$')

        ax.plot(self.params.gamma, self.params.beta,
                marker='o', markersize=6, markerfacecolor='orange',
                markeredgecolor='black', markeredgewidth=1)

        ax.set_title('Bifurkációs diagram')

        ax.grid(visible=True, color='lightgray')

        ax.set_xlabel('Gyógyulási ráta ($\\gamma$)')
        ax.set_ylabel('Átadási ráta ($\\beta$)')

        ax.set_xlim(left=0, right=axis_max)
        ax.set_ylim(bottom=0, top=axis_max)

        ax.legend()
