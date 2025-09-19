from django import forms

class CreateNewTask(forms.Form):
    title = forms.CharField(
        label="Titulo de tarea",
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-3 py-2 rounded-lg border-2 border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-400'
        })
    )
    description = forms.CharField(
        label="Descripción de la tarea",
        widget=forms.Textarea(attrs={
            'class': 'w-full px-3 py-2 rounded-lg border-2 border-gray-300 focus:outline-none focus:ring-2 focus:ring-green-400',
            'rows': 4
        })
    )

class CreateNewProject(forms.Form):
    name = forms.CharField(label="Nombre del proyecto", max_length=200)