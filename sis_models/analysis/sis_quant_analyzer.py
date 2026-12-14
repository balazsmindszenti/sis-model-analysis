import numpy as np
from scipy.integrate import solve_ivp

from sis_models.analysis.sis_model_params import SISModelParams


class SISQuantAnalyzer:
    """
    Conducts a quantitative analysis of the SIS models, which includes the
    numerical solutions.
    """
    def __init__(self, params: SISModelParams):
        """
        Constructor.
        :param SISModelParams params: includes the parameters of the SIS model
        """
        self.params = params

    def get_numerical_solution(self, model: str, init_infs: int,
                               t_max: int) -> dict[str, np.ndarray]:
        """
        Calculate the numerical solution of an IVP of the selected SIS model.
        :param str model: which model to calculate ('standard' or 'saturated')
        :param int init_infs: initial number of infectious individuals
        :param int t_max: until when should the IVP be solved
        :raise ValueError: if the given model type is invalid
        :return dict[str, np.ndarray]: the time steps and the solution
        """
        ts = np.linspace(start=0, stop=t_max, num=201)
        if model == 'standard':
            sol = solve_ivp(fun=self.standard_sis_model, t_span=(0, t_max),
                            y0=[init_infs], t_eval=ts)
        elif model == 'saturated':
            sol = solve_ivp(fun=self.saturated_sis_model, t_span=(0, t_max),
                            y0=[init_infs], t_eval=ts)
        else:
            raise ValueError(
                "That model type is unsupported, supported models are: "
                "'standard', 'saturated'."
            )

        solution = {'time_vector': ts,
                    'solution_vector': sol.y}

        return solution

    def standard_sis_model(self,
                           ts: float | np.ndarray,
                           infs: float | np.ndarray) -> np.ndarray:
        """
        The differential equation tracking the number of infectious individuals
        in the standard SIS model.
        :param float | np.ndarray ts: the units of time
        :param float | np.ndarray infs: the number of infectious individuals
        :return float | np.ndarray: the differential equation
        """
        std_inc = (self.params.beta * (self.params.pop - infs) * infs
                   / self.params.pop)
        recovery_rate = self.params.gamma * infs

        return std_inc - recovery_rate

    def saturated_sis_model(self,
                            ts: float | np.ndarray,
                            infs: float | np.ndarray) -> float | np.ndarray:
        """
        The differential equation tracking the number of infectious individuals
        in the SIS model with saturation.
        :param float | np.ndarray ts: the units of time
        :param float | np.ndarray infs: the number of infectious individuals
        :return float | np.ndarray: the differential equation
        """
        sat_inc = (self.params.beta * (self.params.pop - infs) * infs
                   / (self.params.pop + self.params.alpha * infs))
        recovery_rate = self.params.gamma * infs

        return sat_inc - recovery_rate
