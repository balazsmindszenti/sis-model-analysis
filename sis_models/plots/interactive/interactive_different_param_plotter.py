from ipywidgets import widgets
import matplotlib.pyplot as plt

from sis_models.model.sis_model_params import SISModelParams
from sis_models.plots.static.different_param_plotter import \
    DifferentParamPlotter


class InteractiveDifferentParamPlotter:
    """
    A static class for creating an interactive plot of the analysis of the SIS
    models with different parametrizations.
    """
    @staticmethod
    def interactive_diff_param_plot(pop: int, init_infs: int, t_max: int,
                                    beta_std: float, gamma_std: float,
                                    beta_sat: float, gamma_sat: float,
                                    alpha: float):
        """
        A static method for creating an interactive plot of the unified
        analysis of the SIS models.
        :param int pop: the population in the models
        :param int init_infs: initial number of infectious individuals
        :param int t_max: length of the time axis
        :param float beta_std: the transmission rate parameter in the standard
               model
        :param float gamma_std: the recovery time parameter in the standard
               model
        :param float beta_sat: the transmission rate parameter in the saturated
               model
        :param float gamma_sat: the recovery time parameter in the saturated
               model
        :param float alpha: the saturation parameter in the saturated model
        """
        params_std = SISModelParams(
            pop=pop, init_infs=init_infs, t_max=t_max,
            beta=beta_std, gamma=gamma_std, alpha=alpha
        )
        params_sat = SISModelParams(
            pop=pop, init_infs=init_infs, t_max=t_max,
            beta=beta_sat, gamma=gamma_sat, alpha=alpha
        )
        different_param_plotter = DifferentParamPlotter(
            params_std=params_std, params_sat=params_sat
        )

        fig = different_param_plotter.get_plot()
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
            min=10, max=200, step=10, value=100,
            description='Népesség száma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['init_infs_slider'] = widgets.IntSlider(
            min=0, max=100, step=1, value=20,
            description='Fertőzők kezdeti száma',
            style=slider_style,
            layout=slider_layout
        )

        sliders['beta_std_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.01, value=0.2,
            description='beta standard',
            style=slider_style,
            layout=slider_layout
        )

        sliders['gamma_std_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.01, value=0.1,
            description='gamma standard',
            style=slider_style,
            layout=slider_layout
        )

        sliders['beta_sat_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.01, value=0.2,
            description='beta saturated',
            style=slider_style,
            layout=slider_layout
        )

        sliders['gamma_sat_slider'] = widgets.FloatSlider(
            min=0.05, max=2, step=0.01, value=0.1,
            description='gamma saturated',
            style=slider_style,
            layout=slider_layout
        )

        sliders['alpha_slider'] = widgets.FloatSlider(
            min=0, max=5, step=0.01, value=0.5,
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
