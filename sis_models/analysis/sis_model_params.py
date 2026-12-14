from dataclasses import dataclass


@dataclass(frozen=True)
class SISModelParams:
    """
    A data class that contains the parameters of a SIS model.
    :param int pop: the population parameter the SIS model (pop > 0)
    :param float beta: the amount of people that one person meets in a
            unit of time (long enough to transfer an infection) (beta > 0)
    :param float gamma: the rate at which infectious individuals become
            susceptibles (recovery rate) (gamma > 0)
    :param float alpha: the saturation effect parameter (alpha >= 0)
    :param int init_infs: initial number of infectious individuals
            (init_infs >= 0 and init_infs <= pop)
    :param int t_max: how much time the model should be solved for
            (t_max > 0)
    """
    pop: int
    beta: float
    gamma: float
    alpha: float
    t_max: int | None = None
    init_infs: int | None = None

    def __post_init__(self):
        """
        Ensuring that correct values were passed.
        :raise ValueError: if the parameters receive an invalid value
        """
        if self.pop <= 0:
            raise ValueError(
                "The population must be greater than zero!"
            )
        elif self.beta <= 0:
            raise ValueError(
                "The transmission parameter (beta) must be greater than zero!"
            )
        elif self.gamma <= 0:
            raise ValueError(
                "The disease recovery time (gamma) must be greater than zero!"
            )
        elif self.alpha < 0:
            raise ValueError(
                "The saturation parameter must be greater than or equal to "
                "zero!"
            )
        elif self.t_max is not None and self.t_max <= 0:
            raise ValueError(
                "The model must be solved up until a positive point in time!"
            )
        elif (self.init_infs is not None
              and (self.init_infs < 0 or self.init_infs > self.pop)):
            raise ValueError(
                "The initial number of infectious individuals must be a "
                "positive number below the total population!"
            )
