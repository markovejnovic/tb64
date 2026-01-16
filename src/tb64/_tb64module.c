#define PY_SSIZE_T_CLEAN
#include <Python.h>

static PyObject *tb64_b64encode(PyObject *self, PyObject *args) {
  Py_buffer input;
  if (!PyArg_ParseTuple(args, "y*", &input)) {
    return NULL;
  }
  PyBuffer_Release(&input);

  PyErr_SetString(PyExc_NotImplementedError, "tb64.b64encode is not implemented yet");
  return NULL;
}

static PyObject *tb64_b64decode(PyObject *self, PyObject *args) {
  Py_buffer input;
  if (!PyArg_ParseTuple(args, "y*", &input)) {
    return NULL;
  }
  PyBuffer_Release(&input);

  PyErr_SetString(PyExc_NotImplementedError, "tb64.b64decode is not implemented yet");
  return NULL;
}

static PyMethodDef tb64_methods[] = {
    {"b64encode", tb64_b64encode, METH_VARARGS,
     "b64encode(data: bytes) -> bytes\n\n"
     "Encode bytes to Base64 ASCII bytes."},
    {"b64decode", tb64_b64decode, METH_VARARGS,
     "b64decode(data: bytes) -> bytes\n\n"
     "Decode Base64 ASCII bytes to raw bytes."},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef tb64_module = {
    PyModuleDef_HEAD_INIT,
    "_tb64",
    "Turbo-Base64 CPython extension (interfaces only).",
    -1,
    tb64_methods,
    NULL,
    NULL,
    NULL,
    NULL,
};

PyMODINIT_FUNC PyInit__tb64(void) { return PyModule_Create(&tb64_module); }
