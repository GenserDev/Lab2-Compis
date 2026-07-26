from SimpleLangListener import SimpleLangListener
from SimpleLangParser import SimpleLangParser
from custom_types import IntType, FloatType, StringType, BoolType

class TypeCheckListener(SimpleLangListener):

  def __init__(self):
    self.errors = []
    self.types = {}

  def enterMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    pass

  def exitMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    op = ctx.op.text

    if op == '%':
      if not self.is_valid_modulo_operation(left_type, right_type):
        self.errors.append(f"Unsupported operand types for %: {left_type} and {right_type}")
      self.types[ctx] = IntType()
      return

    if not self.is_valid_arithmetic_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for * or /: {left_type} and {right_type}")
    self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()

  def enterRelational(self, ctx: SimpleLangParser.RelationalContext):
    pass

  def exitRelational(self, ctx: SimpleLangParser.RelationalContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    if not self.is_valid_relational_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = BoolType()

  def enterEquality(self, ctx: SimpleLangParser.EqualityContext):
    pass

  def exitEquality(self, ctx: SimpleLangParser.EqualityContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    if not self.is_valid_equality_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = BoolType()

  def enterAddSub(self, ctx: SimpleLangParser.AddSubContext):
    pass

  def exitAddSub(self, ctx: SimpleLangParser.AddSubContext):
    left_type = self.types[ctx.expr(0)]
    right_type = self.types[ctx.expr(1)]
    if not self.is_valid_arithmetic_operation(left_type, right_type):
      self.errors.append(f"Unsupported operand types for + or -: {left_type} and {right_type}")
    self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()

  def enterInt(self, ctx: SimpleLangParser.IntContext):
    self.types[ctx] = IntType()

  def enterFloat(self, ctx: SimpleLangParser.FloatContext):
    self.types[ctx] = FloatType()

  def enterString(self, ctx: SimpleLangParser.StringContext):
    self.types[ctx] = StringType()

  def enterBool(self, ctx: SimpleLangParser.BoolContext):
    self.types[ctx] = BoolType()

  def enterParens(self, ctx: SimpleLangParser.ParensContext):
    pass

  def exitParens(self, ctx: SimpleLangParser.ParensContext):
    self.types[ctx] = self.types[ctx.expr()]

  def is_valid_arithmetic_operation(self, left_type, right_type):
    if isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType)):
      return True
    return False

  def is_valid_modulo_operation(self, left_type, right_type):
    return isinstance(left_type, IntType) and isinstance(right_type, IntType)

  def is_valid_relational_operation(self, left_type, right_type):
    return isinstance(left_type, (IntType, FloatType)) and isinstance(right_type, (IntType, FloatType))

  def is_valid_equality_operation(self, left_type, right_type):
    numeric = (IntType, FloatType)
    if isinstance(left_type, numeric) and isinstance(right_type, numeric):
      return True
    return type(left_type) == type(right_type)
