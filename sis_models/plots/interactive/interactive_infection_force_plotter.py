from ipywidgets import widgets
import matplotlib.pyplot as plt

from sis_models.model.sis_model_params import SISModelParams
from sis_models.plots.static.infection_force_plotter \
    import InfectionForcePlotter


class InteractiveInfectionForcePlotter:
    """
    A static class for creating an interactive plot of the force of infection
    of the SIS models.
    """
    @staticmethod
    def interactive_foi_plot(pop: int, beta: float, gamma: float,
                             alpha: float):
        """
        A static method for creating an interactive plot of the forces of the
        infections in the case of a standard and a saturated SIS model.
        :param int pop: the population in the models
        :param float beta: the transmission rate parameter in the models
        :param float gamma: the recovery time parameter in the models
        :param float alpha: the saturation parameter in the saturated model
        """
        params = SISModelParams(pop=pop, beta=beta, gamma=gamma, alpha=alpha)
        foi_plotter = InfectionForcePlotter(params=params)

        fig = foi_plotter.get_plot()

        plt.show()

    @staticmethod
    def create_sliders() -> dict:
        """
        A static method to create the sliders of the interactive plot.
        :return dict: the sliders
        """
        slider_layout = widgets.Layout(width='450px')
        slider_style = {'description_width': '200px'}

        sliders = {}

        sliders['pop_slider'] = widgets.IntSlider(
            min=80, max=200, step=10, value=140,
            description='Népesség száma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['beta_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.05, value=1,
            description='beta',
            style=slider_style,
            layout=slider_layout
        )

        sliders['gamma_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.05, value=0.1,
            description='gamma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['alpha_slider'] = widgets.FloatSlider(
            min=0.7, max=10, step=0.05, value=2,
            description='alpha',
            style=slider_style,
            layout=slider_layout
        )

        return sliders
