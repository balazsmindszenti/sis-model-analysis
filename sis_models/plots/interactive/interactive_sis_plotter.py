from ipywidgets import widgets
import matplotlib.pyplot as plt

from sis_models.model.sis_model_params import SISModelParams
from sis_models.plots.static.sis_plotter import SISPlotter


class InteractiveSISPlotter:
    """
    A static class for creating an interactive plot of the analysis of the
    SIS models with equal non-alpha parameters.
    """
    @staticmethod
    def interactive_sis_plot(pop: int, init_infs: int, t_max: int,
                             beta: float, gamma: float, alpha: float):
        """
        A static method for creating the plot of the analysis of the SIS
        models.
        :param int pop: the population in the models
        :param int init_infs: initial number of infectious individuals
        :param int t_max: length of the time axes
        :param float beta: the transmission rate parameter in the models
        :param float gamma: the recovery time parameter in the models
        :param float alpha: the saturation parameter in the saturated model
        """
        params = SISModelParams(pop=pop, init_infs=init_infs, t_max=t_max,
                                beta=beta, gamma=gamma, alpha=alpha)
        sis_plotter = SISPlotter(params=params)

        fig = sis_plotter.get_subplots()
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
            min=1000, max=500000, step=1000, value=100000,
            description='Népesség száma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['init_infs_slider'] = widgets.IntSlider(
            min=0, max=500000, step=100, value=1000,
            description='Fertőzők kezdeti száma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['beta_slider'] = widgets.FloatSlider(
            min=0.05, max=10, step=0.05, value=0.5,
            description='beta',
            style=slider_style,
            layout=slider_layout
        )

        sliders['gamma_slider'] = widgets.FloatSlider(
            min=0.05, max=10, step=0.05, value=0.2,
            description='gamma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['alpha_slider'] = widgets.FloatSlider(
            min=0, max=10, step=0.05, value=1,
            description='alpha',
            style=slider_style,
            layout=slider_layout
        )

        sliders['t_max_slider'] = widgets.IntSlider(
            min=2, max=100, step=1, value=60,
            description='Maximális idő',
            style=slider_style,
            layout=slider_layout
        )

        # To ensure that the initial number of infectious individuals cannot be
        # set higher than the population
        widgets.jslink(attr1=(sliders['pop_slider'], 'value'),
                       attr2=(sliders['init_infs_slider'], 'max'))

        return sliders
