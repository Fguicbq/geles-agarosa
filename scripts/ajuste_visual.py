"""Ajuste tonal reproducible para la presentación de un recorte RGB."""

def curva(gamma, contraste):
    """Eleva los tonos oscuros y comprime las luces sin modificar la geometría."""
    return [round(255 * contraste * (nivel / 255) ** gamma) for nivel in range(256)]


def _zona(rect, size):
    if (not isinstance(rect, list) or len(rect) != 4
            or any(type(x) is not int for x in rect)):
        raise ValueError("Cada zona tonal debe usar [izquierda, arriba, derecha, abajo] en píxeles enteros.")
    x0, y0, x1, y1 = rect
    ancho, alto = size
    if not (0 <= x0 < x1 <= ancho and 0 <= y0 < y1 <= alto
            and x1 - x0 >= 3 and y1 - y0 >= 3):
        raise ValueError("Las zonas de banda y fondo deben medir al menos 3 × 3 px y quedar dentro del recorte.")
    return tuple(rect)


def _medir_tonos(banda, fondo, lut=None):
    def cuantiles(fragmento, fracciones):
        if lut is None:
            histograma = fragmento.convert("L").histogram()
        else:
            histograma = fragmento.point(lut * 3).convert("L").histogram()
        total = sum(histograma)
        resultados = []
        acumulado = 0
        for nivel, frecuencia in enumerate(histograma):
            acumulado += frecuencia
            while len(resultados) < len(fracciones) and acumulado >= total * fracciones[len(resultados)]:
                resultados.append(nivel)
            if len(resultados) == len(fracciones):
                return resultados

    mediana_banda, = cuantiles(banda, (0.5,))
    p10, mediana_fondo, p90 = cuantiles(fondo, (0.1, 0.5, 0.9))
    return {"mediana_banda": mediana_banda, "mediana_fondo": mediana_fondo,
            "diferencia_banda_fondo": mediana_banda-mediana_fondo, "rango_fondo_p10_p90": p90-p10}


def _supera_revision(antes, despues):
    delta = antes["diferencia_banda_fondo"]
    ruido = antes["rango_fondo_p10_p90"]
    return (
        despues["diferencia_banda_fondo"] >= delta + max(2, 0.12*delta)
        and despues["mediana_fondo"] <= antes["mediana_fondo"] + 16
        and despues["rango_fondo_p10_p90"] <= ruido + max(2, 0.5*ruido)
    )


def preparar_ajuste(recorte, config):
    if not isinstance(config, dict) or config.get("modo") not in ("auto", "manual"):
        raise ValueError("ajuste_visual debe declarar modo auto o manual.")
    modo = config["modo"]
    informe = {"modo": modo, "estado": "sin_mejora", "escala": "luma de pantalla, 0–255"}
    if modo == "manual":
        gamma, contraste = config.get("gamma"), config.get("contraste")
        if (type(gamma) not in (int, float) or not 0.65 <= gamma <= 1
                or type(contraste) not in (int, float) or not 0.85 <= contraste <= 1
                or (gamma, contraste) == (1, 1)):
            raise ValueError("En modo manual usa gamma entre 0,65 y 1 y contraste entre 0,85 y 1, con al menos un cambio.")
        informe.update(estado="aplicado", gamma=gamma, contraste=contraste)
        return curva(gamma, contraste), informe

    if "gamma" in config or "contraste" in config:
        raise ValueError("En modo auto indica zonas. Para fijar gamma y contraste usa modo manual.")
    zonas = config.get("zonas")
    if not isinstance(zonas, list) or not zonas:
        raise ValueError("En modo auto indica al menos una zona con banda y fondo vecino.")
    muestras = []
    for zona in zonas:
        banda = _zona(zona["banda"], recorte.size)
        fondo = _zona(zona["fondo"], recorte.size)
        if (max(banda[0], fondo[0]) < min(banda[2], fondo[2])
                and max(banda[1], fondo[1]) < min(banda[3], fondo[3])):
            raise ValueError("Una zona de banda y su fondo vecino deben estar separados.")
        muestras.append((recorte.crop(banda), recorte.crop(fondo)))
    originales = [_medir_tonos(*par) for par in muestras]
    registro = [{"banda": zona["banda"], "fondo": zona["fondo"], "original": antes}
                for zona, antes in zip(zonas, originales)]
    informe["zonas"] = registro
    if any(a["diferencia_banda_fondo"] < max(2, 0.5*a["rango_fondo_p10_p90"]) for a in originales):
        informe["motivo"] = "Al menos una zona ya es indistinguible de su fondo según el criterio visual."
        return None, informe

    for gamma in (0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65):
        for contraste in (0.98, 0.95, 0.92):
            lut = curva(gamma, contraste)
            editadas = [_medir_tonos(*par, lut=lut) for par in muestras]
            if all(_supera_revision(a, b) for a, b in zip(originales, editadas)):
                for zona, tonos in zip(registro, editadas):
                    zona["editado"] = tonos
                informe.update(estado="aplicado", gamma=gamma, contraste=contraste)
                return lut, informe
    informe["motivo"] = "Las curvas suaves no mejoran todas las zonas sin elevar demasiado su fondo."
    return None, informe
