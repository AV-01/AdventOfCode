from functools import cache

lines = [x.split(" -> ") for x in open('input.txt').read().split("\n")]
wiring = {}
for line in lines:
    wiring[line[1]] = line[0]


@cache
def get_wire_val(wire):
    try:
        value = wiring[wire]
    except:
        return int(wire)
    try:
        return int(value)
    except:
        x = 1
    try:
        return int(wire)
    except:
        x = 1
    if "NOT" in value:
        return 65535 - get_wire_val(value.replace("NOT ", ""))
    if "OR" in value:
        return get_wire_val(value.split(" ")[0]) | get_wire_val(value.split(" ")[2])
    if "AND" in value:
        return get_wire_val(value.split(" ")[0]) & get_wire_val(value.split(" ")[2])
    if "LSHIFT" in value:
        return get_wire_val(value.split(" ")[0]) << get_wire_val(value.split(" ")[2])
    if "RSHIFT" in value:
        return get_wire_val(value.split(" ")[0]) >> get_wire_val(value.split(" ")[2])
    return get_wire_val(value)


@cache
def get_wire_val2(wire):
    try:
        value = wiring[wire]
    except:
        return int(wire)
    try:
        return int(value)
    except:
        x = 1
    try:
        return int(wire)
    except:
        x = 1
    if "NOT" in value:
        return 65535 - get_wire_val2(value.replace("NOT ", ""))
    if "OR" in value:
        return get_wire_val2(value.split(" ")[0]) | get_wire_val2(value.split(" ")[2])
    if "AND" in value:
        return get_wire_val2(value.split(" ")[0]) & get_wire_val2(value.split(" ")[2])
    if "LSHIFT" in value:
        return get_wire_val2(value.split(" ")[0]) << get_wire_val2(value.split(" ")[2])
    if "RSHIFT" in value:
        return get_wire_val2(value.split(" ")[0]) >> get_wire_val2(value.split(" ")[2])
    return get_wire_val2(value)


new_b_val = get_wire_val("a")
wiring["b"] = new_b_val
print(get_wire_val2("a"))
