# Match GitHub access to the work

Use these as proposed minimums for the repository involved. Public
contributions generally work through forks and pull requests. Repository
grants require an authorized repository admin or organization owner.

| Work | Typical minimum | Approval |
| --- | --- | --- |
| Contribute a change or report a problem | Public read access and a fork for proposing changes. Read access to a private repository when the work needs it. | A repository admin approves a private repository grant. |
| Triage issues and route pull requests | Triage on the relevant repository to label, prioritize and manage incoming issues. | A repository admin approves the scoped triage grant. |
| Review changes | Public or repository Read for comments and feedback. Write only for a designated reviewer whose approval must count under branch rules or who needs to merge. | A repository admin approves the Write grant and follows review rules. |
| Manage repository settings or grants | Admin on that repository for tasks that require it. Organization Owner is reserved for organization settings. | An organization owner approves elevated access. |

[GitHub repository roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization)
and [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
describe the permissions and review rules.

## Grant or review access

1. Confirm the person's work, repository and minimum role using the private
   handover record. Check effective access from organization base
   permissions, teams and direct collaborator roles. Prefer an existing
   scoped team where that matches the work.
2. Have an authorized admin update repository access or have an organization
   owner update membership. Ask the person to confirm they can perform the
   intended action with their own account.
3. At handover, review each team, direct grant and integration against the
   assigned work. Remove outdated grants after sensitive work has a new
   owner. For a departing operator, review inherited access and revoke or
   rotate shared credentials and deploy keys they could still use. Keep
   account and recovery details in the private handover record.

[Manage team access](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-team-access-to-an-organization-repository)
and [remove an organization member](https://docs.github.com/en/organizations/managing-membership-in-your-organization/removing-a-member-from-your-organization).
