# -*- coding: utf-8 -*-

from __future__ import division, print_function

import numpy as np

from .red_blue import RedBlueMove

__all__ = ["StretchMove"]


class StretchMove(RedBlueMove):
    """
    A `Goodman & Weare (2010)
    <http://msp.berkeley.edu/camcos/2010/5-1/p04.xhtml>`_ "stretch move" with
    parallelization as described in `Foreman-Mackey et al. (2013)
    <http://arxiv.org/abs/1202.3665>`_.

    :param a: (optional)
        The stretch scale parameter. (default: ``2.0``)

    """
    def __init__(self, a=2.0, **kwargs):
        self.a = a
        super(StretchMove, self).__init__(**kwargs)

    def get_proposal(self, s, c, random):
        """TODO: Implement this function"""
        # Generate stretch parameter z from g(z) ∝ 1/√z for z ∈ [1/a, a]
        # Using inverse transform: z = ((a - 1) * u + 1)^2 / a where u ~ U(0,1)
        u = random.rand()
        z = ((self.a - 1.0) * u + 1.0) ** 2 / self.a
    
        # Select random walker from complementary ensemble
        j = random.randint(len(c))
    
        # Propose new position: q = c_j + z * (s - c_j)
        q = c[j] + z * (s - c[j])
    
        # Calculate proposal factor (z^(ndim-1))
        factor = z ** (len(s) - 1)
    
        return q, factor
