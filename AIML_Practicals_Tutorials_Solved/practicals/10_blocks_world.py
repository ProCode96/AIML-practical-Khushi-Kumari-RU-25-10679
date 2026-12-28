"""Exp 10: Blocks World state validation (title-based task)."""
def valid_state(on, blocks):
    if set(on) - set(blocks): return False, "Unknown block"
    supports=list(on.values())
    if len(supports)!=len(set(supports)): return False, "A block supports multiple blocks (not allowed here)"
    if any(a==b for a,b in on.items()): return False, "A block cannot be on itself"
    for block in on:
        seen={block}; cur=on.get(block)
        while cur in on:
            if cur in seen: return False, "Cycle detected"
            seen.add(cur); cur=on[cur]
    return True, "Configuration is valid"
if __name__ == "__main__":
    blocks={"A","B","C"}; state={"A":"B","B":"C"}
    print(valid_state(state,blocks))
