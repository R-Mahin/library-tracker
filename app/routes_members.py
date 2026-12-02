from flask import Blueprint, current_app, redirect, render_template, request, url_for
from app.models import Member

members_bp = Blueprint("members", __name__)


# List all members or register a new member (FR2)
@members_bp.route("/members", methods=["GET", "POST"])
def list_members():
    """List all registered members or register a new member.
    ---
    parameters:
      - name: name
        in: formData
        type: string
        required: false
        description: Member full name (required on POST)
      - name: email
        in: formData
        type: string
        required: false
        description: Member email address (required on POST)
    responses:
      200:
        description: HTML page listing all members
      302:
        description: Redirect to /members after registration
    """
    member_repo = current_app.config["MEMBER_REPO"]
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        member_repo.add(Member(id=None, name=name, email=email))
        return redirect(url_for("members.list_members"))

    members = member_repo.list_all()
    return render_template("members.html", members=members)
