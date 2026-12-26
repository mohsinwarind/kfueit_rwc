from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=80,
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
        error_messages={"required": "Please sign the letter with your name."},
    )
    email = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(attrs={"autocomplete": "email"}),
        error_messages={
            "required": "Please add your email so we can reply.",
            "invalid": "This email address doesn't look complete.",
        },
    )
    subject = forms.CharField(
        max_length=120,
        error_messages={"required": "Please add a subject."},
    )
    message = forms.CharField(
        max_length=5000,
        widget=forms.Textarea(attrs={"rows": 8}),
        error_messages={"required": "The letter is empty. Please write a message."},
    )
    # Honeypot: hidden from people, filled in by bots.
    website = forms.CharField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ("name", "subject", "message"):
            # Lets an Urdu letter run right to left as it is typed.
            self.fields[name].widget.attrs["dir"] = "auto"

    def clean_name(self):
        return " ".join(self.cleaned_data["name"].split())

    def clean_subject(self):
        # A line break here would be a header injection attempt.
        return " ".join(self.cleaned_data["subject"].split())

    @property
    def is_spam(self):
        return bool(self.cleaned_data.get("website"))
