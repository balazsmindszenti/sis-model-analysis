import matplotlib.pyplot as plt

from sis_models.analysis.sis_quant_analyzer import SISQuantAnalyzer
from sis_models.model.sis_model_params import SISModelParams


class DifferentParamPlotter:
    """
    A class to plot the solutions of the two SIS models on the same graph.
    """
    def __init__(self, params_std: SISModelParams, params_sat: SISModelParams):
        """
        Constructor.
        :param SISModelParams params_std: includes the parameters of the SIS
               model with standard incidence rate
        :param SISModelParams params_sat: includes the parameters of the SIS
               model with saturated incidence rate
        :raise ValueError: if the parameters meant to be equal aren't equal
        """
        self.params_std = params_std
        self.params_sat = params_sat

        self.check_values()

    def check_values(self):
        """
        Ensures that the parameters that are meant to be harmonized actually
        are harmonized.
        :raise ValueError: if the parameters meant to be equal aren't equal
        """
        if self.params_std.pop != self.params_sat.pop:
            raise ValueError(
                "The two models must have the same population count!"
            )
        elif self.params_std.t_max != self.params_sat.t_max:
            raise ValueError(
                "The two models must solve the equations for the same amount "
                "of time!"
            )
        elif self.params_std.init_infs != self.params_sat.init_infs:
            raise ValueError(
                "The two models have the same number of initially infected "
                "individuals!"
            )

    def get_plot(self, width: int = 5, height: int = 5) -> plt.Figure:
        """
        Construct the plot.
        :param int width: width of the figure in inches
        :param int height: height of the figure in inches
        :return plt.Figure: the created figure
        """
        fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(width, height))

        std_quant_analyzer = SISQuantAnalyzer(params=self.params_std)
        sat_quant_analyzer = SISQuantAnalyzer(params=self.params_sat)

        std_sol = std_quant_analyzer.get_numerical_solution(
            model='standard', init_infs=self.params_std.init_infs,
            t_max=self.params_std.t_max
        )
        sat_sol = sat_quant_analyzer.get_numerical_solution(
            model='saturated', init_infs=self.params_sat.init_infs,
            t_max=self.params_sat.t_max
        )

        ax.plot(std_sol['time_vector'], std_sol['solution_vector'][0],
                c='darkred', label='Standard modell megoldása')
        ax.plot(sat_sol['time_vector'], sat_sol['solution_vector'][0],
                c='darkblue', label='Szaturációs modell megoldása')

        self.format_plot(fig=fig, ax=ax)

        ax.legend()

        fig.tight_layout()

        return fig

    def format_plot(self, fig: plt.Figure, ax: plt.Axes):
        """
        A method to format the plot.
        :param plt.Figure fig: the figure to be formatted
        :param plt.Axes ax: the plot to be formatted
        """
        # Parameters that must be equal
        pop = self.params_std.pop
        t_max = self.params_std.t_max
        init_infs = self.params_std.init_infs

        # Parameters that can be different
        beta_std = self.params_std.beta
        gamma_std = self.params_std.gamma
        beta_sat = self.params_sat.beta
        gamma_sat = self.params_sat.gamma
        alpha = self.params_sat.alpha

        fig.suptitle(
            'SIS modellek elemzése eltérő parametrizációval \n'
            f'$\\text{{Népesség}} = {pop}, '
            f'\\text{{fertőzöttek kezdeti száma}} = {init_infs}, '
            f'\\text{{maximális idő}} = {t_max},$\n'
            '$\\text{standard modell paraméterei: } '
            f'\\beta = {beta_std}, \\gamma = {gamma_std},$\n'
            '$\\text{szaturációs modell paraméterei: } '
            f'\\beta = {beta_sat}, \\gamma = {gamma_sat}, '
            f'\\alpha = {alpha}.$',
            fontsize=12, y=0.98
        )

        ax.set_title('A modellek megoldásai')

        ax.set_xlim(left=0, right=t_max)
        ax.set_xlabel('Idő')
        ax.set_ylim(bottom=0, top=200)
        ax.set_ylabel('Fertőzöttek száma')

        # Denoting equilibria
        std_endemic_eqb = (beta_std - gamma_std) * pop / beta_std
        sat_endemic_eqb = (
            (beta_sat - gamma_sat) * pop / (alpha * gamma_sat + beta_sat)
        )
        ax.axhline(y=std_endemic_eqb, c='pink')
        ax.axhline(y=sat_endemic_eqb, c='lightblue')
