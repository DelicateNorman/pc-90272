"""Mutate the exact cut checks in memory. Original scripts must pass first."""

from controls import reject

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    f = "cut_check.py"
    reject(
        f,
        "for hits, w, t in supports(len(cut), e, g):",
        "for hits, w, t in supports(len(cut), e, g + [(keep.index(v),len(cut),a) for j,k,a in E for v,u in ((j,k),(k,j)) if u in U and v in cut]):",
        "pinning the boundary of a deleted component",
    )
    reject(f, "2 * contacts[i, j]", "contacts[i, j]", "omitted second orientation")
    reject(
        f,
        "means[y] * pair[y][v]",
        "means[y] * raw[y][v]",
        "propagation in the full graph instead of the residual graph",
    )
    reject(
        "schur_check.py", "12 * cap**2", "Q(1, 4) * cap**2", "undersized matrix bound"
    )
