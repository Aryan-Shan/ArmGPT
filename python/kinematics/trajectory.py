import math
from typing import Union, List, Tuple, Dict, Any


class TrajectoryPlanner:
    """
    Joint-Space Trajectory Planner utilizing Cubic Polynomial Interpolation.
    Supports multi-joint smooth path interpolation between a starting configuration 
    and a goal configuration over a specified time duration.
    """

    def __init__(
        self,
        q_start: Union[List[float], float],
        q_goal: Union[List[float], float],
        duration: float,
        loop_delay: float = 0.02,
    ) -> None:
        """
        Initializes the planner.

        Args:
            q_start (List[float] or float): Initial joint angle(s) in degrees.
            q_goal (List[float] or float): Target joint angle(s) in degrees.
            duration (float): Trajectory execution time in seconds.
            loop_delay (float): Discretization time step in seconds (default 20ms = 50Hz).
        """
        self.is_single: bool = isinstance(q_start, (int, float))

        if self.is_single:
            # Cast single value inputs to lists
            self.q0: List[float] = [float(q_start)]  # type: ignore
            self.qf: List[float] = [float(q_goal)]  # type: ignore
        else:
            self.q0 = [float(q) for q in q_start]  # type: ignore
            self.qf = [float(q) for q in q_goal]  # type: ignore

        self.duration: float = float(duration)
        self.dt: float = float(loop_delay)

        # Verify duration is non-zero
        if self.duration <= 0.0:
            raise ValueError("Trajectory duration must be greater than zero.")

        self.num_joints: int = len(self.q0)
        if len(self.qf) != self.num_joints:
            raise ValueError("Start and Goal configurations must have identical dimensions.")

    def get_state(self, t: float) -> Dict[str, Union[List[float], float]]:
        """
        Computes the analytical position, velocity, and acceleration of all joints at time t.

        Args:
            t (float): Evaluation time in seconds.

        Returns:
            Dict[str, Union[List[float], float]]: A dictionary with keys 'position', 
            'velocity', and 'acceleration' mapped to their values (list-of-floats or float).
        """
        pos: List[float] = []
        vel: List[float] = []
        acc: List[float] = []

        # Clamp time parameters to trajectory boundaries
        t_clamped: float = max(0.0, min(self.duration, t))

        for i in range(self.num_joints):
            q0_i: float = self.q0[i]
            qf_i: float = self.qf[i]
            diff: float = qf_i - q0_i

            if t <= 0.0:
                pos.append(q0_i)
                vel.append(0.0)
                acc.append(0.0)
            elif t >= self.duration:
                pos.append(qf_i)
                vel.append(0.0)
                acc.append(0.0)
            else:
                # Cubic polynomial coefficients calculation
                # a0 = q0
                # a1 = 0
                # a2 = 3 * diff / T^2
                # a3 = -2 * diff / T^3
                T2: float = self.duration ** 2
                T3: float = self.duration ** 3

                a2: float = 3.0 * diff / T2
                a3: float = -2.0 * diff / T3

                p: float = q0_i + a2 * (t_clamped ** 2) + a3 * (t_clamped ** 3)
                v: float = 2.0 * a2 * t_clamped + 3.0 * a3 * (t_clamped ** 2)
                a: float = 2.0 * a2 + 6.0 * a3 * t_clamped

                pos.append(p)
                vel.append(v)
                acc.append(a)

        if self.is_single:
            return {
                "position": pos[0],
                "velocity": vel[0],
                "acceleration": acc[0]
            }
        else:
            return {
                "position": pos,
                "velocity": vel,
                "acceleration": acc
            }

    def generate_trajectory(
        self
    ) -> Tuple[List[float], List[Any], List[Any], List[Any]]:
        """
        Generates the discrete time series arrays for the full trajectory.

        Returns:
            Tuple[List[float], List[Any], List[Any], List[Any]]: Time steps,
            position points, velocity points, and acceleration points.
        """
        num_steps: int = int(math.ceil(self.duration / self.dt)) + 1
        time_steps: List[float] = [i * self.dt for i in range(num_steps)]

        # Ensure the final point hits exactly T
        if time_steps[-1] < self.duration:
            time_steps.append(self.duration)
        elif time_steps[-1] > self.duration:
            time_steps[-1] = self.duration

        positions: List[Any] = []
        velocities: List[Any] = []
        accelerations: List[Any] = []

        for t in time_steps:
            state: Dict[str, Any] = self.get_state(t)
            positions.append(state["position"])
            velocities.append(state["velocity"])
            accelerations.append(state["acceleration"])

        return time_steps, positions, velocities, accelerations
