# Generated from grammar/FusionFlow.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,60,233,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,1,0,1,0,1,0,5,0,60,8,0,10,0,12,0,63,9,0,1,0,4,0,66,8,0,
        11,0,12,0,67,1,0,1,0,1,1,1,1,1,1,1,1,5,1,76,8,1,10,1,12,1,79,9,1,
        1,1,1,1,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,4,1,4,1,4,1,5,1,5,1,5,5,5,
        96,8,5,10,5,12,5,99,9,5,1,6,1,6,1,6,1,6,1,6,3,6,106,8,6,1,7,1,7,
        1,7,1,7,1,7,3,7,113,8,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,123,
        8,8,1,8,1,8,1,8,1,8,1,8,1,8,5,8,131,8,8,10,8,12,8,134,9,8,1,9,1,
        9,1,9,1,9,1,10,1,10,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,
        1,11,1,11,3,11,153,8,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,1,11,
        1,11,5,11,164,8,11,10,11,12,11,167,9,11,1,12,1,12,1,12,3,12,172,
        8,12,1,12,1,12,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,13,1,14,
        1,14,1,14,5,14,188,8,14,10,14,12,14,191,9,14,1,15,1,15,3,15,195,
        8,15,1,15,1,15,1,16,1,16,1,16,3,16,202,8,16,1,17,1,17,1,18,1,18,
        1,19,1,19,3,19,210,8,19,1,20,1,20,1,20,1,20,1,20,3,20,217,8,20,1,
        21,1,21,1,22,1,22,1,23,1,23,1,24,1,24,1,25,1,25,1,26,1,26,1,27,1,
        27,1,27,0,2,16,22,28,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,
        32,34,36,38,40,42,44,46,48,50,52,54,0,9,1,0,31,36,1,0,37,38,1,0,
        39,41,1,0,1,4,1,0,6,10,1,0,11,14,1,0,15,21,2,0,43,43,45,47,1,0,28,
        29,232,0,61,1,0,0,0,2,71,1,0,0,0,4,82,1,0,0,0,6,84,1,0,0,0,8,87,
        1,0,0,0,10,92,1,0,0,0,12,100,1,0,0,0,14,112,1,0,0,0,16,122,1,0,0,
        0,18,135,1,0,0,0,20,139,1,0,0,0,22,152,1,0,0,0,24,168,1,0,0,0,26,
        175,1,0,0,0,28,184,1,0,0,0,30,192,1,0,0,0,32,201,1,0,0,0,34,203,
        1,0,0,0,36,205,1,0,0,0,38,209,1,0,0,0,40,216,1,0,0,0,42,218,1,0,
        0,0,44,220,1,0,0,0,46,222,1,0,0,0,48,224,1,0,0,0,50,226,1,0,0,0,
        52,228,1,0,0,0,54,230,1,0,0,0,56,57,3,8,4,0,57,58,5,51,0,0,58,60,
        1,0,0,0,59,56,1,0,0,0,60,63,1,0,0,0,61,59,1,0,0,0,61,62,1,0,0,0,
        62,65,1,0,0,0,63,61,1,0,0,0,64,66,3,2,1,0,65,64,1,0,0,0,66,67,1,
        0,0,0,67,65,1,0,0,0,67,68,1,0,0,0,68,69,1,0,0,0,69,70,5,0,0,1,70,
        1,1,0,0,0,71,72,5,22,0,0,72,73,3,4,2,0,73,77,5,54,0,0,74,76,3,6,
        3,0,75,74,1,0,0,0,76,79,1,0,0,0,77,75,1,0,0,0,77,78,1,0,0,0,78,80,
        1,0,0,0,79,77,1,0,0,0,80,81,5,55,0,0,81,3,1,0,0,0,82,83,3,34,17,
        0,83,5,1,0,0,0,84,85,3,14,7,0,85,86,5,51,0,0,86,7,1,0,0,0,87,88,
        5,24,0,0,88,89,3,52,26,0,89,90,5,49,0,0,90,91,3,10,5,0,91,9,1,0,
        0,0,92,97,3,12,6,0,93,94,5,50,0,0,94,96,3,12,6,0,95,93,1,0,0,0,96,
        99,1,0,0,0,97,95,1,0,0,0,97,98,1,0,0,0,98,11,1,0,0,0,99,97,1,0,0,
        0,100,105,3,36,18,0,101,102,5,35,0,0,102,103,3,12,6,0,103,104,5,
        36,0,0,104,106,1,0,0,0,105,101,1,0,0,0,105,106,1,0,0,0,106,13,1,
        0,0,0,107,108,3,22,11,0,108,109,5,30,0,0,109,110,3,22,11,0,110,113,
        1,0,0,0,111,113,3,24,12,0,112,107,1,0,0,0,112,111,1,0,0,0,113,15,
        1,0,0,0,114,115,6,8,-1,0,115,116,5,52,0,0,116,117,3,16,8,0,117,118,
        5,53,0,0,118,123,1,0,0,0,119,120,5,27,0,0,120,123,3,16,8,4,121,123,
        3,18,9,0,122,114,1,0,0,0,122,119,1,0,0,0,122,121,1,0,0,0,123,132,
        1,0,0,0,124,125,10,3,0,0,125,126,5,25,0,0,126,131,3,16,8,4,127,128,
        10,2,0,0,128,129,5,26,0,0,129,131,3,16,8,3,130,124,1,0,0,0,130,127,
        1,0,0,0,131,134,1,0,0,0,132,130,1,0,0,0,132,133,1,0,0,0,133,17,1,
        0,0,0,134,132,1,0,0,0,135,136,3,22,11,0,136,137,3,20,10,0,137,138,
        3,22,11,0,138,19,1,0,0,0,139,140,7,0,0,0,140,21,1,0,0,0,141,142,
        6,11,-1,0,142,143,5,52,0,0,143,144,3,22,11,0,144,145,5,53,0,0,145,
        153,1,0,0,0,146,153,3,26,13,0,147,153,3,24,12,0,148,153,3,30,15,
        0,149,150,7,1,0,0,150,153,3,22,11,5,151,153,3,32,16,0,152,141,1,
        0,0,0,152,146,1,0,0,0,152,147,1,0,0,0,152,148,1,0,0,0,152,149,1,
        0,0,0,152,151,1,0,0,0,153,165,1,0,0,0,154,155,10,4,0,0,155,156,5,
        42,0,0,156,164,3,22,11,4,157,158,10,3,0,0,158,159,7,2,0,0,159,164,
        3,22,11,4,160,161,10,2,0,0,161,162,7,1,0,0,162,164,3,22,11,3,163,
        154,1,0,0,0,163,157,1,0,0,0,163,160,1,0,0,0,164,167,1,0,0,0,165,
        163,1,0,0,0,165,166,1,0,0,0,166,23,1,0,0,0,167,165,1,0,0,0,168,169,
        3,38,19,0,169,171,5,52,0,0,170,172,3,28,14,0,171,170,1,0,0,0,171,
        172,1,0,0,0,172,173,1,0,0,0,173,174,5,53,0,0,174,25,1,0,0,0,175,
        176,5,23,0,0,176,177,5,52,0,0,177,178,3,16,8,0,178,179,5,50,0,0,
        179,180,3,22,11,0,180,181,5,50,0,0,181,182,3,22,11,0,182,183,5,53,
        0,0,183,27,1,0,0,0,184,189,3,22,11,0,185,186,5,50,0,0,186,188,3,
        22,11,0,187,185,1,0,0,0,188,191,1,0,0,0,189,187,1,0,0,0,189,190,
        1,0,0,0,190,29,1,0,0,0,191,189,1,0,0,0,192,194,5,56,0,0,193,195,
        3,28,14,0,194,193,1,0,0,0,194,195,1,0,0,0,195,196,1,0,0,0,196,197,
        5,57,0,0,197,31,1,0,0,0,198,202,3,52,26,0,199,202,5,48,0,0,200,202,
        3,54,27,0,201,198,1,0,0,0,201,199,1,0,0,0,201,200,1,0,0,0,202,33,
        1,0,0,0,203,204,5,45,0,0,204,35,1,0,0,0,205,206,5,44,0,0,206,37,
        1,0,0,0,207,210,5,45,0,0,208,210,3,40,20,0,209,207,1,0,0,0,209,208,
        1,0,0,0,210,39,1,0,0,0,211,217,3,42,21,0,212,217,3,46,23,0,213,217,
        3,44,22,0,214,217,3,48,24,0,215,217,3,50,25,0,216,211,1,0,0,0,216,
        212,1,0,0,0,216,213,1,0,0,0,216,214,1,0,0,0,216,215,1,0,0,0,217,
        41,1,0,0,0,218,219,7,3,0,0,219,43,1,0,0,0,220,221,5,5,0,0,221,45,
        1,0,0,0,222,223,7,4,0,0,223,47,1,0,0,0,224,225,7,5,0,0,225,49,1,
        0,0,0,226,227,7,6,0,0,227,51,1,0,0,0,228,229,7,7,0,0,229,53,1,0,
        0,0,230,231,7,8,0,0,231,55,1,0,0,0,18,61,67,77,97,105,112,122,130,
        132,152,163,165,171,189,194,201,209,216
    ]

class FusionFlowParser ( Parser ):

    grammarFileName = "FusionFlow.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'input_workflow'", "'output_workflow'", 
                     "'max_concurrency'", "'workflow_timeout'", "'program_path'", 
                     "'step_name'", "'step_instruction'", "'step_executor'", 
                     "'step_timeout'", "'max_attempts'", "'consumes'", "'produces'", 
                     "'foreach_item'", "'resource_requirement'", "'agent_config'", 
                     "'allowed_tool'", "'max_output_tokens'", "'temperature'", 
                     "'reasoning_effort'", "'max_turns'", "'agent_system_prompt'", 
                     "'workflow'", "'if'", "'const'", "<INVALID>", "<INVALID>", 
                     "'!'", "<INVALID>", "<INVALID>", "'=='", "'='", "'!='", 
                     "'<='", "'>='", "'<'", "'>'", "'+'", "'-'", "'*'", 
                     "'/'", "'%'", "'^'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "':'", "','", 
                     "';'", "'('", "')'", "'{'", "'}'", "'['", "']'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "WORKFLOW", "IF", "CONST", 
                      "AND", "OR", "NOT", "TRUE", "FALSE", "ASSERT_EQ", 
                      "NUMERIC_EQ", "NOT_EQUALS", "LTE", "GTE", "LT", "GT", 
                      "PLUS", "MINUS", "STAR", "DIVIDE", "MODULO", "CARET", 
                      "NUMBER", "UPID", "LOWID", "RELATIVE_PATH_ID", "QUOTEDCONSTANTID", 
                      "STRING_LITERAL", "COLON", "COMMA", "SEMICOLON", "LPAREN", 
                      "RPAREN", "LBRACE", "RBRACE", "LBRACK", "RBRACK", 
                      "WS", "LINE_COMMENT", "BLOCK_COMMENT" ]

    RULE_workflowFile = 0
    RULE_workflowDecl = 1
    RULE_workflowName = 2
    RULE_workflowItem = 3
    RULE_constDecl = 4
    RULE_conceptNameList = 5
    RULE_typeRef = 6
    RULE_assertion = 7
    RULE_formula = 8
    RULE_comparison = 9
    RULE_comparisonOp = 10
    RULE_term = 11
    RULE_operatorCall = 12
    RULE_ifExpression = 13
    RULE_termList = 14
    RULE_listLiteral = 15
    RULE_atomicTerm = 16
    RULE_identifier = 17
    RULE_conceptName = 18
    RULE_operatorName = 19
    RULE_workflowBuiltinOperator = 20
    RULE_workflowOwnerOperator = 21
    RULE_programOwnerOperator = 22
    RULE_stepOwnerOperator = 23
    RULE_dataResourceOperator = 24
    RULE_agentOwnerOperator = 25
    RULE_constantName = 26
    RULE_booleanLiteral = 27

    ruleNames =  [ "workflowFile", "workflowDecl", "workflowName", "workflowItem", 
                   "constDecl", "conceptNameList", "typeRef", "assertion", 
                   "formula", "comparison", "comparisonOp", "term", "operatorCall", 
                   "ifExpression", "termList", "listLiteral", "atomicTerm", 
                   "identifier", "conceptName", "operatorName", "workflowBuiltinOperator", 
                   "workflowOwnerOperator", "programOwnerOperator", "stepOwnerOperator", 
                   "dataResourceOperator", "agentOwnerOperator", "constantName", 
                   "booleanLiteral" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    WORKFLOW=22
    IF=23
    CONST=24
    AND=25
    OR=26
    NOT=27
    TRUE=28
    FALSE=29
    ASSERT_EQ=30
    NUMERIC_EQ=31
    NOT_EQUALS=32
    LTE=33
    GTE=34
    LT=35
    GT=36
    PLUS=37
    MINUS=38
    STAR=39
    DIVIDE=40
    MODULO=41
    CARET=42
    NUMBER=43
    UPID=44
    LOWID=45
    RELATIVE_PATH_ID=46
    QUOTEDCONSTANTID=47
    STRING_LITERAL=48
    COLON=49
    COMMA=50
    SEMICOLON=51
    LPAREN=52
    RPAREN=53
    LBRACE=54
    RBRACE=55
    LBRACK=56
    RBRACK=57
    WS=58
    LINE_COMMENT=59
    BLOCK_COMMENT=60

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class WorkflowFileContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(FusionFlowParser.EOF, 0)

        def constDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.ConstDeclContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.ConstDeclContext,i)


        def SEMICOLON(self, i:int=None):
            if i is None:
                return self.getTokens(FusionFlowParser.SEMICOLON)
            else:
                return self.getToken(FusionFlowParser.SEMICOLON, i)

        def workflowDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.WorkflowDeclContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.WorkflowDeclContext,i)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowFile




    def workflowFile(self):

        localctx = FusionFlowParser.WorkflowFileContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_workflowFile)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==24:
                self.state = 56
                self.constDecl()
                self.state = 57
                self.match(FusionFlowParser.SEMICOLON)
                self.state = 63
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 65 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 64
                self.workflowDecl()
                self.state = 67 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==22):
                    break

            self.state = 69
            self.match(FusionFlowParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WORKFLOW(self):
            return self.getToken(FusionFlowParser.WORKFLOW, 0)

        def workflowName(self):
            return self.getTypedRuleContext(FusionFlowParser.WorkflowNameContext,0)


        def LBRACE(self):
            return self.getToken(FusionFlowParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(FusionFlowParser.RBRACE, 0)

        def workflowItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.WorkflowItemContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.WorkflowItemContext,i)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowDecl




    def workflowDecl(self):

        localctx = FusionFlowParser.WorkflowDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_workflowDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 71
            self.match(FusionFlowParser.WORKFLOW)
            self.state = 72
            self.workflowName()
            self.state = 73
            self.match(FusionFlowParser.LBRACE)
            self.state = 77
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 77098168474402814) != 0):
                self.state = 74
                self.workflowItem()
                self.state = 79
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 80
            self.match(FusionFlowParser.RBRACE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identifier(self):
            return self.getTypedRuleContext(FusionFlowParser.IdentifierContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowName




    def workflowName(self):

        localctx = FusionFlowParser.WorkflowNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_workflowName)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 82
            self.identifier()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assertion(self):
            return self.getTypedRuleContext(FusionFlowParser.AssertionContext,0)


        def SEMICOLON(self):
            return self.getToken(FusionFlowParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowItem




    def workflowItem(self):

        localctx = FusionFlowParser.WorkflowItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_workflowItem)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            self.assertion()
            self.state = 85
            self.match(FusionFlowParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONST(self):
            return self.getToken(FusionFlowParser.CONST, 0)

        def constantName(self):
            return self.getTypedRuleContext(FusionFlowParser.ConstantNameContext,0)


        def COLON(self):
            return self.getToken(FusionFlowParser.COLON, 0)

        def conceptNameList(self):
            return self.getTypedRuleContext(FusionFlowParser.ConceptNameListContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_constDecl




    def constDecl(self):

        localctx = FusionFlowParser.ConstDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_constDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 87
            self.match(FusionFlowParser.CONST)
            self.state = 88
            self.constantName()
            self.state = 89
            self.match(FusionFlowParser.COLON)
            self.state = 90
            self.conceptNameList()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConceptNameListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def typeRef(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TypeRefContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TypeRefContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(FusionFlowParser.COMMA)
            else:
                return self.getToken(FusionFlowParser.COMMA, i)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_conceptNameList




    def conceptNameList(self):

        localctx = FusionFlowParser.ConceptNameListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_conceptNameList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 92
            self.typeRef()
            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 93
                self.match(FusionFlowParser.COMMA)
                self.state = 94
                self.typeRef()
                self.state = 99
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeRefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conceptName(self):
            return self.getTypedRuleContext(FusionFlowParser.ConceptNameContext,0)


        def LT(self):
            return self.getToken(FusionFlowParser.LT, 0)

        def typeRef(self):
            return self.getTypedRuleContext(FusionFlowParser.TypeRefContext,0)


        def GT(self):
            return self.getToken(FusionFlowParser.GT, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_typeRef




    def typeRef(self):

        localctx = FusionFlowParser.TypeRefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_typeRef)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 100
            self.conceptName()
            self.state = 105
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==35:
                self.state = 101
                self.match(FusionFlowParser.LT)
                self.state = 102
                self.typeRef()
                self.state = 103
                self.match(FusionFlowParser.GT)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssertionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TermContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TermContext,i)


        def ASSERT_EQ(self):
            return self.getToken(FusionFlowParser.ASSERT_EQ, 0)

        def operatorCall(self):
            return self.getTypedRuleContext(FusionFlowParser.OperatorCallContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_assertion




    def assertion(self):

        localctx = FusionFlowParser.AssertionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_assertion)
        try:
            self.state = 112
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 107
                self.term(0)
                self.state = 108
                self.match(FusionFlowParser.ASSERT_EQ)
                self.state = 109
                self.term(0)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 111
                self.operatorCall()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FormulaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.left = None # FormulaContext
            self.right = None # FormulaContext

        def LPAREN(self):
            return self.getToken(FusionFlowParser.LPAREN, 0)

        def formula(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.FormulaContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.FormulaContext,i)


        def RPAREN(self):
            return self.getToken(FusionFlowParser.RPAREN, 0)

        def NOT(self):
            return self.getToken(FusionFlowParser.NOT, 0)

        def comparison(self):
            return self.getTypedRuleContext(FusionFlowParser.ComparisonContext,0)


        def AND(self):
            return self.getToken(FusionFlowParser.AND, 0)

        def OR(self):
            return self.getToken(FusionFlowParser.OR, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_formula



    def formula(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = FusionFlowParser.FormulaContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 16
        self.enterRecursionRule(localctx, 16, self.RULE_formula, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 122
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 115
                self.match(FusionFlowParser.LPAREN)
                self.state = 116
                self.formula(0)
                self.state = 117
                self.match(FusionFlowParser.RPAREN)
                pass

            elif la_ == 2:
                self.state = 119
                self.match(FusionFlowParser.NOT)
                self.state = 120
                self.formula(4)
                pass

            elif la_ == 3:
                self.state = 121
                self.comparison()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 132
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,8,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 130
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
                    if la_ == 1:
                        localctx = FusionFlowParser.FormulaContext(self, _parentctx, _parentState)
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_formula)
                        self.state = 124
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 125
                        self.match(FusionFlowParser.AND)
                        self.state = 126
                        localctx.right = self.formula(4)
                        pass

                    elif la_ == 2:
                        localctx = FusionFlowParser.FormulaContext(self, _parentctx, _parentState)
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_formula)
                        self.state = 127
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 128
                        self.match(FusionFlowParser.OR)
                        self.state = 129
                        localctx.right = self.formula(3)
                        pass

             
                self.state = 134
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,8,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ComparisonContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TermContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TermContext,i)


        def comparisonOp(self):
            return self.getTypedRuleContext(FusionFlowParser.ComparisonOpContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_comparison




    def comparison(self):

        localctx = FusionFlowParser.ComparisonContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_comparison)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 135
            self.term(0)
            self.state = 136
            self.comparisonOp()
            self.state = 137
            self.term(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparisonOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERIC_EQ(self):
            return self.getToken(FusionFlowParser.NUMERIC_EQ, 0)

        def NOT_EQUALS(self):
            return self.getToken(FusionFlowParser.NOT_EQUALS, 0)

        def LT(self):
            return self.getToken(FusionFlowParser.LT, 0)

        def LTE(self):
            return self.getToken(FusionFlowParser.LTE, 0)

        def GT(self):
            return self.getToken(FusionFlowParser.GT, 0)

        def GTE(self):
            return self.getToken(FusionFlowParser.GTE, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_comparisonOp




    def comparisonOp(self):

        localctx = FusionFlowParser.ComparisonOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_comparisonOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 139
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 135291469824) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.left = None # TermContext
            self.op = None # Token
            self.right = None # TermContext

        def LPAREN(self):
            return self.getToken(FusionFlowParser.LPAREN, 0)

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TermContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TermContext,i)


        def RPAREN(self):
            return self.getToken(FusionFlowParser.RPAREN, 0)

        def ifExpression(self):
            return self.getTypedRuleContext(FusionFlowParser.IfExpressionContext,0)


        def operatorCall(self):
            return self.getTypedRuleContext(FusionFlowParser.OperatorCallContext,0)


        def listLiteral(self):
            return self.getTypedRuleContext(FusionFlowParser.ListLiteralContext,0)


        def PLUS(self):
            return self.getToken(FusionFlowParser.PLUS, 0)

        def MINUS(self):
            return self.getToken(FusionFlowParser.MINUS, 0)

        def atomicTerm(self):
            return self.getTypedRuleContext(FusionFlowParser.AtomicTermContext,0)


        def CARET(self):
            return self.getToken(FusionFlowParser.CARET, 0)

        def STAR(self):
            return self.getToken(FusionFlowParser.STAR, 0)

        def DIVIDE(self):
            return self.getToken(FusionFlowParser.DIVIDE, 0)

        def MODULO(self):
            return self.getToken(FusionFlowParser.MODULO, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_term



    def term(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = FusionFlowParser.TermContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 22
        self.enterRecursionRule(localctx, 22, self.RULE_term, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 152
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                self.state = 142
                self.match(FusionFlowParser.LPAREN)
                self.state = 143
                self.term(0)
                self.state = 144
                self.match(FusionFlowParser.RPAREN)
                pass

            elif la_ == 2:
                self.state = 146
                self.ifExpression()
                pass

            elif la_ == 3:
                self.state = 147
                self.operatorCall()
                pass

            elif la_ == 4:
                self.state = 148
                self.listLiteral()
                pass

            elif la_ == 5:
                self.state = 149
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==37 or _la==38):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 150
                self.term(5)
                pass

            elif la_ == 6:
                self.state = 151
                self.atomicTerm()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 165
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 163
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                    if la_ == 1:
                        localctx = FusionFlowParser.TermContext(self, _parentctx, _parentState)
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_term)
                        self.state = 154
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 155
                        localctx.op = self.match(FusionFlowParser.CARET)
                        self.state = 156
                        localctx.right = self.term(4)
                        pass

                    elif la_ == 2:
                        localctx = FusionFlowParser.TermContext(self, _parentctx, _parentState)
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_term)
                        self.state = 157
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 158
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3848290697216) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 159
                        localctx.right = self.term(4)
                        pass

                    elif la_ == 3:
                        localctx = FusionFlowParser.TermContext(self, _parentctx, _parentState)
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_term)
                        self.state = 160
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 161
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==37 or _la==38):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 162
                        localctx.right = self.term(3)
                        pass

             
                self.state = 167
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class OperatorCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def operatorName(self):
            return self.getTypedRuleContext(FusionFlowParser.OperatorNameContext,0)


        def LPAREN(self):
            return self.getToken(FusionFlowParser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(FusionFlowParser.RPAREN, 0)

        def termList(self):
            return self.getTypedRuleContext(FusionFlowParser.TermListContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_operatorCall




    def operatorCall(self):

        localctx = FusionFlowParser.OperatorCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_operatorCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 168
            self.operatorName()
            self.state = 169
            self.match(FusionFlowParser.LPAREN)
            self.state = 171
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 77098168474402814) != 0):
                self.state = 170
                self.termList()


            self.state = 173
            self.match(FusionFlowParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(FusionFlowParser.IF, 0)

        def LPAREN(self):
            return self.getToken(FusionFlowParser.LPAREN, 0)

        def formula(self):
            return self.getTypedRuleContext(FusionFlowParser.FormulaContext,0)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(FusionFlowParser.COMMA)
            else:
                return self.getToken(FusionFlowParser.COMMA, i)

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TermContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TermContext,i)


        def RPAREN(self):
            return self.getToken(FusionFlowParser.RPAREN, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_ifExpression




    def ifExpression(self):

        localctx = FusionFlowParser.IfExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_ifExpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 175
            self.match(FusionFlowParser.IF)
            self.state = 176
            self.match(FusionFlowParser.LPAREN)
            self.state = 177
            self.formula(0)
            self.state = 178
            self.match(FusionFlowParser.COMMA)
            self.state = 179
            self.term(0)
            self.state = 180
            self.match(FusionFlowParser.COMMA)
            self.state = 181
            self.term(0)
            self.state = 182
            self.match(FusionFlowParser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TermListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def term(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(FusionFlowParser.TermContext)
            else:
                return self.getTypedRuleContext(FusionFlowParser.TermContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(FusionFlowParser.COMMA)
            else:
                return self.getToken(FusionFlowParser.COMMA, i)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_termList




    def termList(self):

        localctx = FusionFlowParser.TermListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_termList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 184
            self.term(0)
            self.state = 189
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==50:
                self.state = 185
                self.match(FusionFlowParser.COMMA)
                self.state = 186
                self.term(0)
                self.state = 191
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ListLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LBRACK(self):
            return self.getToken(FusionFlowParser.LBRACK, 0)

        def RBRACK(self):
            return self.getToken(FusionFlowParser.RBRACK, 0)

        def termList(self):
            return self.getTypedRuleContext(FusionFlowParser.TermListContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_listLiteral




    def listLiteral(self):

        localctx = FusionFlowParser.ListLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_listLiteral)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 192
            self.match(FusionFlowParser.LBRACK)
            self.state = 194
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 77098168474402814) != 0):
                self.state = 193
                self.termList()


            self.state = 196
            self.match(FusionFlowParser.RBRACK)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtomicTermContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def constantName(self):
            return self.getTypedRuleContext(FusionFlowParser.ConstantNameContext,0)


        def STRING_LITERAL(self):
            return self.getToken(FusionFlowParser.STRING_LITERAL, 0)

        def booleanLiteral(self):
            return self.getTypedRuleContext(FusionFlowParser.BooleanLiteralContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_atomicTerm




    def atomicTerm(self):

        localctx = FusionFlowParser.AtomicTermContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_atomicTerm)
        try:
            self.state = 201
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [43, 45, 46, 47]:
                self.enterOuterAlt(localctx, 1)
                self.state = 198
                self.constantName()
                pass
            elif token in [48]:
                self.enterOuterAlt(localctx, 2)
                self.state = 199
                self.match(FusionFlowParser.STRING_LITERAL)
                pass
            elif token in [28, 29]:
                self.enterOuterAlt(localctx, 3)
                self.state = 200
                self.booleanLiteral()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentifierContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LOWID(self):
            return self.getToken(FusionFlowParser.LOWID, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_identifier




    def identifier(self):

        localctx = FusionFlowParser.IdentifierContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_identifier)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 203
            self.match(FusionFlowParser.LOWID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConceptNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def UPID(self):
            return self.getToken(FusionFlowParser.UPID, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_conceptName




    def conceptName(self):

        localctx = FusionFlowParser.ConceptNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_conceptName)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 205
            self.match(FusionFlowParser.UPID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperatorNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LOWID(self):
            return self.getToken(FusionFlowParser.LOWID, 0)

        def workflowBuiltinOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.WorkflowBuiltinOperatorContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_operatorName




    def operatorName(self):

        localctx = FusionFlowParser.OperatorNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_operatorName)
        try:
            self.state = 209
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45]:
                self.enterOuterAlt(localctx, 1)
                self.state = 207
                self.match(FusionFlowParser.LOWID)
                pass
            elif token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]:
                self.enterOuterAlt(localctx, 2)
                self.state = 208
                self.workflowBuiltinOperator()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowBuiltinOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def workflowOwnerOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.WorkflowOwnerOperatorContext,0)


        def stepOwnerOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.StepOwnerOperatorContext,0)


        def programOwnerOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.ProgramOwnerOperatorContext,0)


        def dataResourceOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.DataResourceOperatorContext,0)


        def agentOwnerOperator(self):
            return self.getTypedRuleContext(FusionFlowParser.AgentOwnerOperatorContext,0)


        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowBuiltinOperator




    def workflowBuiltinOperator(self):

        localctx = FusionFlowParser.WorkflowBuiltinOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_workflowBuiltinOperator)
        try:
            self.state = 216
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 211
                self.workflowOwnerOperator()
                pass
            elif token in [6, 7, 8, 9, 10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 212
                self.stepOwnerOperator()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 213
                self.programOwnerOperator()
                pass
            elif token in [11, 12, 13, 14]:
                self.enterOuterAlt(localctx, 4)
                self.state = 214
                self.dataResourceOperator()
                pass
            elif token in [15, 16, 17, 18, 19, 20, 21]:
                self.enterOuterAlt(localctx, 5)
                self.state = 215
                self.agentOwnerOperator()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WorkflowOwnerOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FusionFlowParser.RULE_workflowOwnerOperator




    def workflowOwnerOperator(self):

        localctx = FusionFlowParser.WorkflowOwnerOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_workflowOwnerOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 218
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProgramOwnerOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FusionFlowParser.RULE_programOwnerOperator




    def programOwnerOperator(self):

        localctx = FusionFlowParser.ProgramOwnerOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_programOwnerOperator)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 220
            self.match(FusionFlowParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StepOwnerOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FusionFlowParser.RULE_stepOwnerOperator




    def stepOwnerOperator(self):

        localctx = FusionFlowParser.StepOwnerOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_stepOwnerOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 222
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1984) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataResourceOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FusionFlowParser.RULE_dataResourceOperator




    def dataResourceOperator(self):

        localctx = FusionFlowParser.DataResourceOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_dataResourceOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 224
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30720) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AgentOwnerOperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return FusionFlowParser.RULE_agentOwnerOperator




    def agentOwnerOperator(self):

        localctx = FusionFlowParser.AgentOwnerOperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_agentOwnerOperator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 226
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4161536) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstantNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(FusionFlowParser.NUMBER, 0)

        def RELATIVE_PATH_ID(self):
            return self.getToken(FusionFlowParser.RELATIVE_PATH_ID, 0)

        def QUOTEDCONSTANTID(self):
            return self.getToken(FusionFlowParser.QUOTEDCONSTANTID, 0)

        def LOWID(self):
            return self.getToken(FusionFlowParser.LOWID, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_constantName




    def constantName(self):

        localctx = FusionFlowParser.ConstantNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_constantName)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 228
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 255086697644032) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BooleanLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TRUE(self):
            return self.getToken(FusionFlowParser.TRUE, 0)

        def FALSE(self):
            return self.getToken(FusionFlowParser.FALSE, 0)

        def getRuleIndex(self):
            return FusionFlowParser.RULE_booleanLiteral




    def booleanLiteral(self):

        localctx = FusionFlowParser.BooleanLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_booleanLiteral)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 230
            _la = self._input.LA(1)
            if not(_la==28 or _la==29):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[8] = self.formula_sempred
        self._predicates[11] = self.term_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def formula_sempred(self, localctx:FormulaContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def term_sempred(self, localctx:TermContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 2)
         




