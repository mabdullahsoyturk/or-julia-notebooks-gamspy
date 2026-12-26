"""Project scheduling LPs shared by the CPM and PERT notebooks."""

import gamspy as gp


def critical_path(activities):
    """Project duration and the activities without slack."""
    m = gp.Container()
    i = gp.Set(m, "i", records=list(activities), description="activities")
    j = gp.Alias(m, "j", i)
    before = gp.Set(m, "before", [i, j], records=[(p, a) for a, (_, pred) in activities.items() for p in pred])
    duration = gp.Parameter(m, "duration", i, records=[(a, time) for a, (time, _) in activities.items()])
    start = gp.Variable(m, "start", "positive", i)
    end = gp.Variable(m, "end", "positive", description="project duration")

    precedence = gp.Equation(m, "precedence", domain=[i, j])
    precedence[before[i, j]] = start[j] >= start[i] + duration[i]
    finish = gp.Equation(m, "finish", domain=i)
    finish[i] = end >= start[i] + duration[i]

    earliest = gp.Parameter(m, "earliest", i)
    total_start = gp.Sum(i, start[i])
    schedule = gp.Model(m, "schedule", equations=[precedence, finish], problem="LP", sense="min", objective=end)
    schedule.solve()
    assert schedule.status == gp.ModelStatus.OptimalGlobal
    length = schedule.objective_value
    end.fx = length
    early = gp.Model(m, "early", equations=[precedence, finish], problem="LP", sense="min", objective=total_start)
    early.solve()
    assert early.status == gp.ModelStatus.OptimalGlobal
    earliest[i] = start.l[i]
    late = gp.Model(m, "late", equations=[precedence, finish], problem="LP", sense="max", objective=total_start)
    late.solve()
    assert late.status == gp.ModelStatus.OptimalGlobal
    slack = gp.Parameter(m, "slack", i)
    slack[i] = gp.math.Round(start.l[i] - earliest[i], 6)
    return {"objective": length, "critical": [a for a, value in zip(activities, slack.toDense()) if value == 0]}
