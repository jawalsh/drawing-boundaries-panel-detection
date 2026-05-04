<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    xmlns:math="http://www.w3.org/2005/xpath-functions/math"
    exclude-result-prefixes="xs math"
    version="3.0">
    
    <xsl:output method="text" encoding="UTF-8"/>
    
    <xsl:variable name="corpus" select="'kirby_ff'"/>
    
    <xsl:template match="/">
        <xsl:for-each select="//box">
            <xsl:value-of
                select="string-join((
                parent::image/@name,
                @xtl,
                @ytl,
                @xbr,
                @ybr
                ), ',')"/>
            <xsl:text>&#x0D;</xsl:text>
        </xsl:for-each>
    </xsl:template>
    
</xsl:stylesheet>