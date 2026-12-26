from .models import WorkspaceMembership

ROLE_RANK = {
    "owner": 3,
    "admin": 2,
    "manager": 2,
    "member": 1,
}


def get_workspace_membership(user, workspace):
    if not user.is_authenticated:
        return None
    return (
        WorkspaceMembership.objects.enabled()
        .filter(workspace=workspace, user=user)
        .first()
    )


def get_workspace_role(user, workspace):
    if workspace.owner == user and user.is_authenticated:
        return "owner"

    membership = get_workspace_membership(user, workspace)
    if not membership:
        return None
    return membership.role


def has_workspace_role(user, workspace, minimum_role):
    role = get_workspace_role(user, workspace)
    if not role:
        return False
    if ROLE_RANK[role] >= minimum_role:
        return True
    return False
