from django import forms
from .models import Party

class PollingUnitForm(forms.Form):
    polling_unit_name = forms.CharField(max_length=50)
    ward_id = forms.IntegerField()
    lga_id = forms.IntegerField()
    entered_by_user = forms.CharField(max_length=50)


class PartyResultForm(forms.Form):
    def __init__(self, *args, **kwargs):
        parties = kwargs.pop('parties')
        super().__init__(*args, **kwargs)

        for party in parties:
            self.fields[f"score_{party.partyid}"] = forms.IntegerField(
                label=f"{party.partyname} score",
                min_value=0,
                required=True
            )
