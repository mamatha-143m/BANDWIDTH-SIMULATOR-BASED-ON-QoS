# Quality of Service (QoS) Module
MAX_BANDWIDTH = 500


def allocate_bandwidth(priority, requested_bandwidth):

    if priority == 1:
        return requested_bandwidth

    elif priority == 2:
        return requested_bandwidth * 0.75

    else:
        return requested_bandwidth * 0.50


def get_priority_name(priority):

    if priority == 1:
        return "High"

    elif priority == 2:
        return "Medium"

    else:
        return "Low"