from django import forms
from django.db.models import Max

from .models import Aula, Curso, Material, Modulo


class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = [
            "titulo",
            "descricao",
            "turno",
            "modalidade",
            "carga_horaria",
        ]
        labels = {
            "titulo": "Título",
            "descricao": "Descrição",
            "turno": "Turno",
            "modalidade": "Modalidade",
            "carga_horaria": "Carga horária",
        }
        widgets = {
            "descricao": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_carga_horaria(self):
        carga_horaria = self.cleaned_data["carga_horaria"]
        if carga_horaria <= 0:
            raise forms.ValidationError(
                "A carga horária deve ser maior que zero."
            )
        return carga_horaria


class ModuloForm(forms.ModelForm):
    class Meta:
        model = Modulo
        fields = ["titulo", "descricao", "ordem"]
        labels = {
            "titulo": "Título",
            "descricao": "Descrição",
            "ordem": "Ordem",
        }
        widgets = {
            "descricao": forms.Textarea(attrs={"rows": 5}),
        }

    def __init__(self, *args, curso, **kwargs):
        super().__init__(*args, **kwargs)
        sugerir_ordem = not self.instance.pk
        self.curso = curso
        self.instance.curso = curso

        if sugerir_ordem and not self.is_bound:
            ultima = curso.modulos.aggregate(m=Max("ordem"))["m"] or 0
            self.initial["ordem"] = ultima + 1

    def clean_ordem(self):
        ordem = self.cleaned_data["ordem"]
        modulos = Modulo.objects.filter(curso=self.curso, ordem=ordem)
        if self.instance.pk:
            modulos = modulos.exclude(pk=self.instance.pk)
        if modulos.exists():
            raise forms.ValidationError(
                "Já existe um módulo com essa ordem neste curso."
            )
        return ordem


class AulaForm(forms.ModelForm):
    """Formulário do professor para criar/editar aulas de uma matéria.

    A matéria NÃO é um campo do formulário: a view passa a matéria
    (já validada como sendo do professor logado) e o form a associa à aula.

    Uso na view:
        form = AulaForm(request.POST or None, materia=materia, instance=aula)
    """

    class Meta:
        model = Aula
        fields = ["titulo", "conteudo", "ordem"]
        widgets = {
            "titulo": forms.TextInput(attrs={"placeholder": "Título da aula"}),
            "conteudo": forms.Textarea(attrs={"rows": 6}),
        }

    def __init__(self, *args, materia, **kwargs):
        super().__init__(*args, **kwargs)
        sugerir_ordem = not self.instance.pk and not self.instance.materia_id
        self.materia = materia
        self.instance.materia = materia

        # Ao criar, sugere a próxima ordem disponível na matéria.
        if sugerir_ordem and not self.is_bound:
            ultima = materia.aulas.aggregate(m=Max("ordem"))["m"] or 0
            self.initial["ordem"] = ultima + 1

    def clean_ordem(self):
        ordem = self.cleaned_data["ordem"]
        # A matéria não está no form, então o Django não valida a
        # constraint (materia, ordem) sozinho. Fazemos aqui.
        existe = (
            Aula.objects.filter(materia=self.materia, ordem=ordem)
            .exclude(pk=self.instance.pk)
            .exists()
        )
        if existe:
            raise forms.ValidationError(
                "Já existe uma aula com essa ordem nesta matéria."
            )
        return ordem


class MaterialForm(forms.ModelForm):
    """Formulário do professor para anexar um material (arquivo) a uma aula.

    Uso na view (lembre de passar request.FILES):
        form = MaterialForm(
            request.POST or None, request.FILES or None, aula=aula
        )

    No template: <form method="post" enctype="multipart/form-data">
    """

    class Meta:
        model = Material
        fields = ["titulo", "arquivo"]
        widgets = {
            "titulo": forms.TextInput(attrs={"placeholder": "Título do material"}),
        }

    def __init__(self, *args, aula, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.aula = aula