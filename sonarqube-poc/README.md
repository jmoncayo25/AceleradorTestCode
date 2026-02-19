# SonarQube PoC – Scripts Python con problemas intencionales

## Estructura

| Archivo | Severidad esperada | Tipos de issues |
|---|---|---|
| `critical_issues.py` | BLOCKER / CRITICAL | SQL Injection, credenciales hardcodeadas, command injection, deserialización insegura, crypto débil |
| `major_issues.py` | MAJOR | Complejidad cognitiva alta, resource leaks, dead stores, excepciones silenciadas, strings duplicados |
| `minor_issues.py` | MINOR / INFO | Convenciones de nombres, imports no usados, código inalcanzable, comparaciones redundantes, TODOs |

## Reglas de SonarQube que se activan (Python)

### BLOCKER
- `S2068` – Hardcoded credentials
- `S3649` – SQL Injection
- `S4721` – OS Command Injection
- `S5135` – Unsafe deserialization (pickle)

### CRITICAL
- `S4790` – Weak hashing algorithm (MD5/SHA1 para contraseñas)

### MAJOR
- `S3776` – Cognitive Complexity > 15
- `S2095` – Resources should be closed
- `S1854` – Dead stores
- `S1166` – Exception handlers should do more than rethrow
- `S1192` – String literals should not be duplicated
- `S1172` – Unused method parameters

### MINOR / INFO
- `S100`  – Method names should comply with naming convention
- `S101`  – Class names should comply with naming convention
- `S1128` – Unnecessary imports should be removed
- `S1125` – Redundant boolean literals
- `S1763` – Unreachable code
- `S1481` – Unused local variables
- `S2612` – Permissive file permissions
- `S1135` – Track uses of TODO tags

## Cómo usar con SonarQube

```bash
# Asumiendo sonar-scanner instalado y SonarQube corriendo en localhost:9000
sonar-scanner \
  -Dsonar.projectKey=poc-python \
  -Dsonar.sources=. \
  -Dsonar.host.url=http://localhost:9000 \
  -Dsonar.token=<tu_token>
```
