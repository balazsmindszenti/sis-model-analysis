import numpy as np

from sis_models.analysis.sis_model_params import SISModelParams


class SISQualAnalyzer:
    """
    A class to conduct a graphical qualitative analysis comparing the SIS
    models with standard and saturated incidence rate. This analysis includes
    creating the infection rate graphs of both models, as well as their
    direction fields, along with a calculation of the force of the infection.
    """
    def __init__(self, params: SISModelParams):
        """
        Constructor.
        :param SISModelParams params: includes the parameters of the SIS model
        """
        self.params = params

    def get_direction_field(self, t_max: int = 100) -> dict[str, np.ndarray]:
        """
        We construct the direction fields for the standard and saturated
        incidence rates.
        :param int t_max: how long the time axis should be
        :return dict[str, np.ndarray]: the direction field's parameters
        """
        derivs = self.calc_derivatives(number=16)

        t_m, i_m = np.meshgrid(
            np.linspace(start=0, stop=t_max, num=16),
            derivs['infectious']
        )

        aspect_ratio = t_max / self.params.pop

        # Standard model derivatives
        v_m_std = (derivs['standard'].reshape((-1, 1))
                   + np.zeros(shape=(16, 16)))
        u_m_std = np.ones_like(a=v_m_std)

        # Saturated model derivatives
        v_m_sat = (derivs['saturated'].reshape((-1, 1))
                   + np.zeros(shape=(16, 16)))
        u_m_sat = np.ones_like(a=v_m_sat)

        # Aligning vectors
        u_m_std /= aspect_ratio
        u_m_sat /= aspect_ratio

        # Normalizing vectors
        lengths_std = np.sqrt(v_m_std ** 2 + u_m_std ** 2)
        u_m_std /= lengths_std
        v_m_std /= lengths_std

        lengths_sat = np.sqrt(v_m_sat ** 2 + u_m_sat ** 2)
        u_m_sat /= lengths_sat
        v_m_sat /= lengths_sat

        direction_field = {
            'time_vector': t_m,
            'infectious': i_m,
            'dt_standard': u_m_std,
            'di_standard': v_m_std,
            'dt_saturated': u_m_sat,
            'di_saturated': v_m_sat
        }

        return direction_field

    def calc_derivatives(self, number: int = 201) -> dict[str, np.ndarray]:
        """
        Calculate the rate of change of the infective population based on the
        infective population in the SIS models with standard and saturated
        incidence rates.
        :param int number: how many values are calculated in the discretisation
        :return dict[str, np.ndarray]: the infective number vector and the
                calculated values for the rate of change for both models
        """
        infs = np.linspace(start=0, stop=self.params.pop, num=number)

        nominator = self.params.beta * (self.params.pop - infs) * infs

        std_inc_rate = nominator / self.params.pop
        sat_inc_rate = nominator / (self.params.pop + self.params.alpha * infs)
        recovery_rate = self.params.gamma * infs

        di_std = std_inc_rate - recovery_rate
        di_sat = sat_inc_rate - recovery_rate

        deriv_data = {'infectious': infs,
                      'standard': di_std,
                      'saturated': di_sat}

        return deriv_data

    def get_foi_data(self) -> dict[str, np.ndarray | float]:
        """
        Calculates the force of infection for all possible number of infectious
        individuals and the half-saturation point.
        :return dict[str, np.ndarray | float]: data to plot the force of
                infection
        """
        infs = np.linspace(start=0, stop=self.params.pop, num=201)

        nominator = self.params.beta * infs

        foi_std = nominator / self.params.pop
        foi_sat = nominator / (self.params.pop + self.params.alpha * infs)

        half_sat = self.params.pop / self.params.alpha

        foi_data = {'infectious': infs,
                    'standard': foi_std,
                    'saturated': foi_sat,
                    'half_sat': half_sat}

        return foi_data
