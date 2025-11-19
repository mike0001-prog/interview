from django.shortcuts import render
from .models import PollingUnit,AnnouncedPuResults,Lga
from django.db.models import Sum
# Create your views here.

def display_polling_unit(request):
    polling_unit = PollingUnit.objects.all()
    announced_result = AnnouncedPuResults.objects.all()
    context  = {"polling_unit":polling_unit,"announced_result":announced_result}
    return render(request,"polling.html",context)

from django.http import JsonResponse


from .models import Ward, PollingUnit, AnnouncedPuResults

def get_lga_total(request, lga_id):
    # Step 1: wards inside LGA
    wards = Ward.objects.filter(lga_id=lga_id)

    # Step 2: polling units inside these wards
    polling_units = PollingUnit.objects.filter(
        ward_id__in=wards.values('ward_id')
    )

    # Step 3: announced results
    results = AnnouncedPuResults.objects.filter(
        polling_unit_uniqueid__in=polling_units.values('uniqueid')
    )

    # Step 4: total and per-party results
    party_totals = list(
        results.values("party_abbreviation").annotate(
            total_score=Sum("party_score")
        )
    )

    overall_total = results.aggregate(total=Sum("party_score"))["total"]

    return JsonResponse({
        "overall_total": overall_total or 0,
        "party_totals": party_totals,
    })


def lga_results_page(request):
    lgas = Lga.objects.all()
    return render(request, "lga_results_page.html", {"lgas": lgas})


from django.shortcuts import render, redirect
from django.utils import timezone
from django.db import transaction
from .models import PollingUnit, AnnouncedPuResults, Party
from .forms import PollingUnitForm, PartyResultForm

def add_polling_unit_results(request):
    parties = Party.objects.all()

    if request.method == "POST":
        pu_form = PollingUnitForm(request.POST)
        result_form = PartyResultForm(request.POST, parties=parties)

        if pu_form.is_valid() and result_form.is_valid():

            with transaction.atomic():

                # Insert polling unit record
                polling_unit = PollingUnit.objects.create(
                    polling_unit_name=pu_form.cleaned_data["polling_unit_name"],
                    ward_id=pu_form.cleaned_data["ward_id"],
                    lga_id=pu_form.cleaned_data["lga_id"],
                    entered_by_user=pu_form.cleaned_data["entered_by_user"],
                    date_entered=timezone.now(),
                    user_ip_address=request.META.get('REMOTE_ADDR'),
                )

                # Insert party results records
                for party in parties:
                    score = result_form.cleaned_data[f"score_{party.partyid}"]

                    AnnouncedPuResults.objects.create(
                        polling_unit_uniqueid=polling_unit.uniqueid,
                        party_abbreviation=party.partyid,
                        party_score=score,
                        entered_by_user=polling_unit.entered_by_user,
                        date_entered=timezone.now(),
                        user_ip_address=request.META.get('REMOTE_ADDR'),
                    )

            return redirect("add_success")

    else:
        pu_form = PollingUnitForm()
        result_form = PartyResultForm(parties=parties)

    return render(request, "add_polling_unit.html", {
        "pu_form": pu_form,
        "result_form": result_form,
        "parties": parties
    })


def add_success(request):
    return render(request, "success.html")
