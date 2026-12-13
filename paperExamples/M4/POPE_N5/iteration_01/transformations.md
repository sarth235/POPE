Sparse pivot elimination. Intersect the exact-fit hyperplane with the coordinate axis of largest nonzero history. Reconstruct the five fitted outputs and use nonnegativity of the original full SSE as the global lower bound. Input-specific rank is checked exactly.


Let h=(y4,y3,y2,y1), b=y5 (one-based indexing), with y from the frozen MAT field. Choose p maximizing |h_p|. On the zero-cost section z=y, set a_j=0 for j different from p and solve h_p t=b in t=a_p over R. One equation, one unknown, degree 1. If h=0, this section works iff b=0; excluded by exact input check. This restriction selects one representative. All solutions of the original zero-level section satisfy a_p=(b-sum_{j!=p}h_j a_j)/h_p.
