---- MODULE Harness ----
EXTENDS Naturals, FiniteSets
CONSTANT Agents, Root, MaxBudget
VARIABLES rights, revoked, epoch, approvals, budget, effects
vars == <<rights, revoked, epoch, approvals, budget, effects>>
Init == /\ rights = [a \in Agents |-> IF a = Root THEN {"read", "dismiss"} ELSE {}]
        /\ revoked = {}
        /\ epoch = 0
        /\ approvals = {}
        /\ budget = MaxBudget
        /\ effects = {}
Delegate(a, op) == /\ a # Root /\ op \in rights[Root] /\ Root \notin revoked /\ a \notin revoked
                   /\ rights' = [rights EXCEPT ![a] = @ \cup {op}]
                   /\ UNCHANGED <<revoked, epoch, approvals, budget, effects>>
Approve(a) == /\ a \notin revoked /\ "dismiss" \in rights[a]
              /\ approvals' = approvals \cup {<<a, epoch>>}
              /\ UNCHANGED <<rights, revoked, epoch, budget, effects>>
Revoke(a) == /\ revoked' = revoked \cup {a}
             /\ UNCHANGED <<rights, epoch, approvals, budget, effects>>
UpdatePolicy == /\ epoch < 2 /\ epoch' = epoch + 1
                /\ UNCHANGED <<rights, revoked, approvals, budget, effects>>
Execute(a, op) == /\ a \notin revoked /\ Root \notin revoked /\ op \in rights[a] /\ budget > 0
                  /\ (op = "read" \/ <<a,epoch>> \in approvals)
                  /\ budget' = budget - 1
                  /\ effects' = effects \cup {<<a,op,epoch,budget>>}
                  /\ approvals' = IF op = "dismiss" THEN approvals \ {<<a,epoch>>} ELSE approvals
                  /\ UNCHANGED <<rights, revoked, epoch>>
Next == (\E a \in Agents: Approve(a) \/ Revoke(a)) \/ UpdatePolicy \/
        (\E a \in Agents, op \in {"read", "dismiss"}: Delegate(a,op) \/ Execute(a,op))
Spec == Init /\ [][Next]_vars
Attenuation == \A a \in Agents: rights[a] \subseteq rights[Root]
BudgetSafe == budget \in 0..MaxBudget
EffectBound == Cardinality(effects) <= MaxBudget
====
