from django.shortcuts import render, redirect
from .forms import InvitationForm

def invitation(request):

    if request.method == 'POST':

        form = InvitationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    else:

        form = InvitationForm()

    return render(
        request,
        'invitation.html',
        {'form': form}
    )


def success(request):

    return render(
        request,
        'success.html'
    )