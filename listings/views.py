from django.views.generic import CreateView
from django.urls import reverse_lazy
from .models import Item
from .forms import ItemForm


class ItemCreateView(CreateView):
    model = Item
    form_class = ItemForm
    template_name = "listings/item_form.html"
    success_url = reverse_lazy("home")  # change "home" if you want a different redirect

    def form_valid(self, form):
        # attach the logged-in user’s username automatically
        form.instance.username = self.request.user.username
        return super().form_valid(form)
